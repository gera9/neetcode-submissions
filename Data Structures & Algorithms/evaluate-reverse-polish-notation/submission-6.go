func evalRPN(tokens []string) int {
    s := NewStack[int]()

	for _, token := range tokens {
		switch token {
		case "+":
			a, b := s.Pop(), s.Pop()
			s.Push(a + b)
		case "-":
			a, b := s.Pop(), s.Pop()
			s.Push(b - a)
		case "*":
			a, b := s.Pop(), s.Pop()
			s.Push(a * b)
		case "/":
			a, b := s.Pop(), s.Pop()
			s.Push(b / a)
		default:
			num, _ := strconv.Atoi(token)
			s.Push(num)
		}
	}

	return s.Pop()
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
