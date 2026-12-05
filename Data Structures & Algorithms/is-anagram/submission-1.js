class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
        let sBucket = {}
        let tBucket = {}
        if(s.length != t.length) return false

        for(let i in s){
            sBucket[s[i]] = (sBucket[s[i]] || 0) +1
        }for(let i in t){
            tBucket[t[i]] = (tBucket[t[i]] || 0) +1
        }
        for(let i in sBucket){
            if(sBucket[i] != tBucket[i]) return false
        }
        return true
    }
}
