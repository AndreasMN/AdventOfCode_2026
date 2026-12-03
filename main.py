from timers import log_execution

##############: DAY 1 :#######################
def day_1():
    print("Day One:")
    from day1.one import One
    one = One()

    @log_execution
    def part_one():
        return one.part_one()

    @log_execution
    def part_two():
        return one.part_two()

    return (part_one(), part_two())


##############: DAY 2 :#######################
def day_2():
    print("Day two:")
    from day2.two import Two
    two = Two()

    @log_execution
    def part_one():
        return two.part_one(two.program)

    @log_execution
    def part_two():
        return two.part_two()
    
    return (part_one(), part_two())

##############: DAY 3 :#######################
def day_3():
    print("Day three:")
    from day3.three import Three   
    three = Three()

    @log_execution
    def part_one():
        return three.part_one()

    @log_execution
    def part_two():
        return three.part_two()
    
    return (part_one(), part_two())


if __name__ == "__main__":
    day_3()