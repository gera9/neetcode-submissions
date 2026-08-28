type MinStack struct {
    elements []int
    mins []int
}

func Constructor() MinStack {
    return MinStack{
        elements: make([]int, 0),
        mins: make([]int, 0),
    }
}

func (this *MinStack) Push(val int) {
    if len(this.elements) == 0 {
        this.elements = append(this.elements, val)
        this.mins = append(this.mins, val)
        return
    }

    this.elements = append(this.elements, val)

    minsN := this.mins[len(this.mins)-1]
    this.mins = append(this.mins, min(minsN, val))
}

func (this *MinStack) Pop() {
    n := len(this.elements)-1

    this.elements[n] = 0
    this.elements = this.elements[:n]

    n = len(this.mins)-1
    this.mins[n] = 0
    this.mins = this.mins[:n]
}

func (this *MinStack) Top() int {
    return this.elements[len(this.elements)-1]
}

func (this *MinStack) GetMin() int {
    return this.mins[len(this.mins)-1]
}
