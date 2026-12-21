class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # dict that holds key sorted anagram value array of words that fit there
        anagrams_map = { }

        unicode_offset = ord("a")

        # for every word in the list of strings
        for word in strs:
            frequency = [0] * 26
            for letter in word:
                # generate key
                index = ord(letter) - unicode_offset
                frequency[index] += 1
            key = tuple(frequency)

            # if it already exists in our dict, append the array in there
            if key in anagrams_map:
                anagrams_map[key].append(word)
            else:
                # otherwise set it with a new array
                anagrams_map[key] = [word]

        return list(anagrams_map.values())