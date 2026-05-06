class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        track = []
        for i in nums:
            if i in track:
                print('Found i, retunring false')
                return True
            else:
                track.append(i)
            print(f'For i {i}, track is {track}')
        return False
