/* Summary statistics for the iiko daily sales CSV (C99, no dependencies).
   Build: gcc -std=c99 -O2 -Wall -o sales_stats c/sales_stats.c
   Usage: ./sales_stats data/sales_train.csv                              */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_ROWS 5000
#define LINE_MAX_LEN 1024
#define DAYS 7
#define MONTHS 12

static const char *DAY_NAMES[DAYS] = {"Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"};

typedef struct {
    int order_count;
    int day_of_week; /* 1 = Monday */
    int month;
} Row;

static int find_column(const char *header_src, const char *name) {
    char buf[LINE_MAX_LEN];                     /* strtok modifies its input, so work on a copy */
    strncpy(buf, header_src, sizeof buf - 1);
    buf[sizeof buf - 1] = '\0';
    int idx = 0;
    char *tok = strtok(buf, ",\r\n");
    while (tok) {
        if (strcmp(tok, name) == 0) return idx;
        tok = strtok(NULL, ",\r\n");
        idx++;
    }
    return -1;
}

static int cmp_int(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}

int main(int argc, char *argv[]) {
    if (argc < 2) {
        fprintf(stderr, "usage: %s data.csv\n", argv[0]);
        return 1;
    }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("open"); return 1; }

    char line[LINE_MAX_LEN];
    if (!fgets(line, sizeof line, f)) { fprintf(stderr, "empty file\n"); return 1; }
    int c_order = find_column(line, "OrderCount");
    int c_dow = find_column(line, "DayOfWeek");
    int c_month = find_column(line, "Month");
    if (c_order < 0 || c_dow < 0 || c_month < 0) { fprintf(stderr, "missing columns\n"); return 1; }

    static Row rows[MAX_ROWS];
    static int orders[MAX_ROWS];
    int n = 0;
    while (n < MAX_ROWS && fgets(line, sizeof line, f)) {
        char *tok[32];
        int k = 0;
        char *p = strtok(line, ",\r\n");
        while (p && k < 32) { tok[k++] = p; p = strtok(NULL, ",\r\n"); }
        if (k <= c_order || k <= c_dow || k <= c_month) continue;
        rows[n].order_count = atoi(tok[c_order]);
        rows[n].day_of_week = atoi(tok[c_dow]);
        rows[n].month = atoi(tok[c_month]);
        orders[n] = rows[n].order_count;
        n++;
    }
    fclose(f);
    if (n == 0) { fprintf(stderr, "no data rows\n"); return 1; }

    long long total = 0; int zeros = 0;
    double day_sum[DAYS] = {0}; int day_n[DAYS] = {0};
    for (int i = 0; i < n; i++) {
        total += rows[i].order_count;
        if (rows[i].order_count == 0) zeros++;
        int d = rows[i].day_of_week - 1;
        if (d >= 0 && d < DAYS) { day_sum[d] += rows[i].order_count; day_n[d]++; }
    }
    qsort(orders, (size_t)n, sizeof orders[0], cmp_int);
    double median = (n % 2) ? orders[n / 2] : (orders[n / 2 - 1] + orders[n / 2]) / 2.0;

    printf("days=%d total_orders=%lld mean_per_day=%.2f median=%.1f zero_days=%d\n",
           n, total, (double)total / n, median, zeros);
    for (int d = 0; d < DAYS; d++) {
        if (day_n[d] > 0)
            printf("weekday %s: %.2f\n", DAY_NAMES[d], day_sum[d] / day_n[d]);
    }
    return 0;
}
