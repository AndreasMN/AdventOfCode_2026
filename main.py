from timers import log_execution

@log_execution
def day_1():
    from day1 import one
    part_one = one.part_one()
    part_two = one.part_two()

    return (part_one, part_two)


if __name__ == "__main__":
    day_1()