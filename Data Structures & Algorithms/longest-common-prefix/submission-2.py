class TrieNode:
    def __init__(self, data):
        self.data = data
        self.child = [None]*26
        self.is_word_terminated = False
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # build trie based on strs, save the head node
        head = TrieNode(None)
        for s in strs:
            if not s:
                return ""
            cur = head
            for c in s:
                if not cur.child[ord(c) - ord("a")]:
                    new_node = TrieNode(c)
                    cur.child[ord(c) - ord("a")] = new_node
                cur = cur.child[ord(c) - ord("a")]
            cur.is_word_terminated = True
        
        # so starting from the head, if only if there is only one child character => add the character to the longest common prefix => move to that character node
        def whether_one_child(child_arr):
            count = 0
            the_one = None
            for child in child_arr:
                if child:
                    if count == 1:
                        return None
                    count+=1
                    the_one = child
            return the_one
        cur = head
        res = ""
        one = whether_one_child(cur.child)
        while one:
            res += one.data
            cur = one
            if cur.is_word_terminated:
                return res
            one = whether_one_child(cur.child)
        
        return res
            