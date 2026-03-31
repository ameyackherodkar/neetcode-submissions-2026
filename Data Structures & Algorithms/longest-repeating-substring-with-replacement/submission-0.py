class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        '''
        Sliding Window Approach. :
        '''
        freq = {}
        left, max_freq, max_window = 0,0,0

        for right in range(len(s)):
            #step 1 : update the hashmap with the freq of the char
            char_right = s[right]
            freq[char_right] = freq.get(char_right,0) + 1

            #step 2 : cal. max. freq
            max_freq = max(max_freq, freq[char_right])

            #step 3: window length and check if that window len. is greater than k or not, if it is, then move left ptr 
            win_length = right - left + 1
            if win_length - max_freq > k:
                char_left = s[left]
                freq[char_left] -= 1
                left += 1
            
            win_length = right - left + 1
            max_window = max(win_length, max_window)

        return max_window

        