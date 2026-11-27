// Summary statistics for the iiko daily sales CSV (standard library only).
// Run: go run ./go ../data/sales_train.csv
package main

import (
	"encoding/csv"
	"fmt"
	"os"
	"strconv"
)

var days = [7]string{"Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"}

func index(header []string, name string) int {
	for i, h := range header {
		if h == name {
			return i
		}
	}
	return -1
}

func main() {
	if len(os.Args) < 2 {
		fmt.Fprintln(os.Stderr, "usage: salesstats data.csv")
		os.Exit(1)
	}
	f, err := os.Open(os.Args[1])
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	defer f.Close()

	records, err := csv.NewReader(f).ReadAll()
	if err != nil || len(records) < 2 {
		fmt.Fprintln(os.Stderr, "cannot parse CSV")
		os.Exit(1)
	}
	cOrder, cDow := index(records[0], "OrderCount"), index(records[0], "DayOfWeek")
	if cOrder < 0 || cDow < 0 {
		fmt.Fprintln(os.Stderr, "missing columns")
		os.Exit(1)
	}

	var total int64
	var nDays, zeros int
	var sum [8]float64
	var cnt [8]int
	for _, rec := range records[1:] {
		if len(rec) <= cOrder || len(rec) <= cDow {
			continue
		}
		orders, _ := strconv.ParseInt(rec[cOrder], 10, 64)
		dow, _ := strconv.Atoi(rec[cDow])
		total += orders
		nDays++
		if orders == 0 {
			zeros++
		}
		if dow >= 1 && dow <= 7 {
			sum[dow] += float64(orders)
			cnt[dow]++
		}
	}
	fmt.Printf("days=%d total_orders=%d mean_per_day=%.2f zero_days=%d\n",
		nDays, total, float64(total)/float64(nDays), zeros)
	for d := 1; d <= 7; d++ {
		if cnt[d] > 0 {
			fmt.Printf("weekday %s: %.2f\n", days7(d), sum[d]/float64(cnt[d]))
		}
	}
}

func days7(d int) string { return days[d-1] }
