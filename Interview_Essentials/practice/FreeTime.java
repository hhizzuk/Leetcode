import java.util.*;

/*
 * PRACTICE PROBLEM: Free Time
 *
 * Your calendar has bookings as {start, end} hours (end is exclusive, so {9, 10} is one hour).
 * Bookings can overlap each other, are NOT sorted, and may start before your work day begins or
 * run past its end. Your work day runs from dayStart to dayEnd.
 *
 * Return the total number of FREE hours inside the work day.
 *
 * Example: bookings = {{9,12},{11,14},{16,18}}, day 8 to 20.
 *   busy: 9-14 (5 hours) and 16-18 (2 hours) = 7, so free = 12 - 7 = 5.
 *
 * Run: java FreeTime.java
 */
/*


*/
class FreeTime {

    static int freeHours(int[][] bookings, int dayStart, int dayEnd) {
        // TODO
        boolean[] busy = new boolean[dayEnd - dayStart];
        return -1;
    }

    public static void main(String[] args) {
        check("example", freeHours(new int[][]{{9, 12}, {11, 14}, {16, 18}}, 8, 20), 5);
        check("no bookings", freeHours(new int[][]{}, 8, 20), 12);
        check("one inside another", freeHours(new int[][]{{9, 17}, {10, 12}}, 8, 20), 4);
        check("touching bookings", freeHours(new int[][]{{9, 10}, {10, 11}}, 8, 20), 10);
        check("outside the day gets clipped", freeHours(new int[][]{{6, 9}, {19, 23}}, 8, 20), 10);
        check("whole day busy", freeHours(new int[][]{{0, 24}}, 8, 20), 0);
        check("unsorted", freeHours(new int[][]{{16, 18}, {9, 12}, {11, 14}}, 8, 20), 5);
        check("zero-length booking", freeHours(new int[][]{{12, 12}}, 8, 20), 12);
        // Add your own tests.
    }

    static void check(String name, int got, int expected) {
        System.out.println((got == expected ? "PASS " : "FAIL ") + name + (got == expected ? "" : "  got " + got + ", expected " + expected));
    }
}
