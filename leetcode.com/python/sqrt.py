class Solution:
	def mySqrt(self, x: int) -> int:
		if x < 0:
			raise ValueError("Cannot compute real square root of a negative number.")
		if x == 0:
			return 0
			
		tolerance: float = 1e-10
		guess: float = x / 2.0            

		while True:
			next_guess: float = 0.5 * (guess + x / guess)
			if abs(next_guess - guess) <= tolerance:
				guess = next_guess
				break
			guess = next_guess            
			
		return int(guess)