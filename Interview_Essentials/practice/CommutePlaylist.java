import java.util.*;

/*
 * PRACTICE PROBLEM: Commute Playlist
 *
 * You have a playlist of songs. songs[i] is the length of song i in minutes (always a positive whole number).
 * Your commute takes exactly `commute` minutes. You want to play a stretch of CONSECUTIVE songs
 * that adds up to exactly `commute`, so the music ends right as you arrive.
 *
 * Return {startIndex, endIndex} (both inclusive) of the LEFTMOST such stretch,
 * or {-1, -1} if there isn't one.
 *
 * Example: songs = [3, 4, 2, 7, 1, 5], commute = 9
 *          3 + 4 + 2 = 9, so return {0, 2}.
 *
 * Run: java CommutePlaylist.java
 *
 * HOW TO PRACTICE (25 min, like the real round):
 *  1. Restate the problem out loud. Ask about edge cases.
 *  2. Work an example by hand.
 *  3. Say the brute force and its complexity.
 *  4. Say your better idea AND why it works, before you code.
 *  5. Code it, narrating. Add your own test cases below.
 *  6. State time and space complexity.
 */

/* 
    THOUGHTS
    --------
    - length of songs arr, chance of getting empty string? len of 1? ..
    - is song[i] unqiue? if numbers can repeat or say u have diff combos that == commute which one do u return
    songs = [1, 2, 10], commute = 4 --> {-1, -1}
    songs = [2, 5, 6, 10, 1, 3, 9], commute = 13 --> {0, 2}, leftmost

    BF: 
      looping through & adding 
        match: return
        no match: start at next index and so on
        O(n^2) 

    Sliding Window:
    left ptr, right ptr @ = 0
    want to keep track of what 
        left ptr & right ptr @ curr_length
    curr_legnth == commute, return

    base case:
    empty? return {-1, -1} 




*/
class CommutePlaylist {

    static int[] findStretch(int[] songs, int commute) {
        if (songs.length == 0) {
            return new int[]{-1, -1};
        }
        
        int l = 0;
        int r = 0;
        int curr_length = 0;

        while (r < songs.length) {
            curr_length += songs[r];

            while (curr_length > commute) {
                curr_length -= songs[l];
                l++;
            }

            if (curr_length == commute) {
                return new int[]{l, r};
            }
            
            r++;
        }

        return new int[]{-1, -1};
    }

    public static void main(String[] args) {
        check("example", findStretch(new int[]{3, 4, 2, 7, 1, 5}, 9), 0, 2);
        check("later start", findStretch(new int[]{2, 7, 1, 5}, 9), 0, 1);
        check("not at the start", findStretch(new int[]{6, 1, 8, 2, 4}, 14), 2, 4);
        check("single song", findStretch(new int[]{9}, 9), 0, 0);
        check("single song inside", findStretch(new int[]{5, 5}, 5), 0, 0);
        check("many ones", findStretch(new int[]{1, 1, 1, 1, 1}, 3), 0, 2);
        check("none", findStretch(new int[]{1, 2, 3}, 100), -1, -1);
        check("empty playlist", findStretch(new int[]{}, 5), -1, -1);

        // Add your own test cases here. Think about: commute of 0, a song longer than the commute,
        // the stretch being the whole playlist
    }

    static void check(String name, int[] got, int start, int end) {
        boolean ok = got.length == 2 && got[0] == start && got[1] == end;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : "  got " + Arrays.toString(got)));
    }
}
