func isValid(str string) bool {
    s := NewStack[rune]()

	for _, c := range str {
		switch c {
		case '(', '{', '[':
			s.Push(c)
		case ')', '}', ']':
			openBracket := s.Pop()
			if c == ')' && openBracket != '(' {
				return false
			}
			if c == '}' && openBracket != '{' {
				return false
			}
			if c == ']' && openBracket != '[' {
				return false
			}
		}
	}

    if s.Length() > 0 {
		return false
	}

	return true
}


type Stack[T any] struct {
	elements []T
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

func (s Stack[T]) Length() int {
	return len(s.elements)
}