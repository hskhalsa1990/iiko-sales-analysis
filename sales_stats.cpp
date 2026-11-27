// Summary statistics for the iiko daily sales CSV (C++17, standard library only).
// Build: g++ -std=c++17 -O2 -Wall -Wextra -o sales_stats cpp/sales_stats.cpp
// Usage: ./sales_stats data/sales_train.csv
#include <algorithm>
#include <array>
#include <cstdio>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>

struct Row {
    int orders;
    int day_of_week;  // 1 = Monday
    int month;
};

static std::vector<std::string> split(const std::string &line) {
    std::vector<std::string> out;
    std::stringstream ss(line);
    std::string tok;
    while (std::getline(ss, tok, ',')) out.push_back(tok);
    return out;
}

static int column_index(const std::vector<std::string> &header, const std::string &name) {
    auto it = std::find(header.begin(), header.end(), name);
    return it == header.end() ? -1 : static_cast<int>(it - header.begin());
}

int main(int argc, char *argv[]) {
    if (argc < 2) {
        std::cerr << "usage: " << argv[0] << " data.csv\n";
        return 1;
    }
    std::ifstream in(argv[1]);
    if (!in) { std::cerr << "cannot open " << argv[1] << "\n"; return 1; }

    std::string line;
    if (!std::getline(in, line)) { std::cerr << "empty file\n"; return 1; }
    auto header = split(line);
    const int c_order = column_index(header, "OrderCount");
    const int c_dow = column_index(header, "DayOfWeek");
    const int c_month = column_index(header, "Month");
    if (c_order < 0 || c_dow < 0 || c_month < 0) { std::cerr << "missing columns\n"; return 1; }

    std::vector<Row> rows;
    while (std::getline(in, line)) {
        auto f = split(line);
        if (static_cast<int>(f.size()) <= std::max({c_order, c_dow, c_month})) continue;
        rows.push_back({std::stoi(f[c_order]), std::stoi(f[c_dow]), std::stoi(f[c_month])});
    }
    if (rows.empty()) { std::cerr << "no data rows\n"; return 1; }

    const long long total = std::accumulate(rows.begin(), rows.end(), 0LL,
                                            [](long long s, const Row &r) { return s + r.orders; });
    const int zeros = static_cast<int>(std::count_if(rows.begin(), rows.end(),
                                                     [](const Row &r) { return r.orders == 0; }));
    std::vector<int> sorted;
    sorted.reserve(rows.size());
    for (const auto &r : rows) sorted.push_back(r.orders);
    std::sort(sorted.begin(), sorted.end());
    const size_t n = sorted.size();
    const double median = (n % 2) ? sorted[n / 2] : (sorted[n / 2 - 1] + sorted[n / 2]) / 2.0;

    std::cout << std::fixed << std::setprecision(2);
    std::printf("days=%zu total_orders=%lld mean_per_day=%.2f median=%.1f zero_days=%d\n",
                n, total, static_cast<double>(total) / n, median, zeros);

    static const std::array<const char *, 7> days = {"Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"};
    std::map<int, std::pair<double, int>> by_day;  // weekday -> (sum, count)
    for (const auto &r : rows) {
        auto &e = by_day[r.day_of_week];
        e.first += r.orders;
        e.second += 1;
    }
    for (const auto &[d, e] : by_day) {
        if (d >= 1 && d <= 7) std::printf("weekday %s: %.2f\n", days[d - 1], e.first / e.second);
    }
    return 0;
}
