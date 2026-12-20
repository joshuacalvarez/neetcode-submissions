class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # dict that holds key sorted anagram value array of words that fit there
        anagrams_map = { }

        # for every word in the list of strings
        for word in strs:
            # if it already exists in our dict, append the array in there
            if (sorted_word := "".join(sorted(word))) in anagrams_map:
                anagrams_map[sorted_word].append(word)
            else:
                # otherwise set it with a new array
                anagrams_map[sorted_word] = [word]

        return list(anagrams_map.values())