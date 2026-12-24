class Solution:
    def videoStitching(self, clips: list[list[int]], time: int) -> int:
        clips.sort(key=lambda x:x[0])
        right = 0
        required = 0
        i = 0
        
        while right < time:
            farthest = right
            while i < len(clips) and clips[i][0] <= right:
                farthest = max(farthest, clips[i][1])
                i += 1
            if farthest == right:
                return -1
            required += 1
            right = farthest
        return required