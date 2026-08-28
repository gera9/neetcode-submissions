func dailyTemperatures(temperatures []int) []int {
	res := make([]int, len(temperatures))
	s := NewStack[[2]int]()

	for i, t := range temperatures {
		for s.Length() > 0 && t > s.Top()[0] {
			v := s.Pop()
			res[v[1]] = i - v[1]
		}

		s.Push([2]int{t, i})
	}

	return res
}
type Stack[T any] struct {
	elements []T
	min      T
}

func NewStack[T any]() *Stack[T] {
	return &Stack[T]{
		elements: make([]T, 0),
	}
}

func (s *Stack[T]) Pop() T {
	var zero T

	if len(s.elements) == 0 {
		return zero
	}

	n := len(s.elements) - 1
	val := s.elements[n]
	// this next line is optional, but it's safer to implement to avoid memory leaks
	s.elements[n] = zero
	s.elements = s.elements[:n]
	return val
}

func (s *Stack[T]) Push(val T) {
	s.elements = append(s.elements, val)
}

func (s Stack[T]) Top() T {
	return s.elements[s.Length()-1]
}

func (s Stack[T]) Length() int {
	return len(s.elements)
}
