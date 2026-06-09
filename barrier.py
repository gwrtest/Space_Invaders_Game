from turtle import Turtle


class BarrierManager:
    def __init__(self):
        self.blocks = []
        self.create_barriers()

    def create_barriers(self):
        barrier_positions = [-260, -90, 80, 250]
        barrier_y = -160

        barrier_shape = [
            " XXXX ",
            "XXXXXX",
            "XX  XX"
        ]

        block_size = 22

        for start_x in barrier_positions:
            for row_index, row in enumerate(barrier_shape):
                for col_index, cell in enumerate(row):
                    if cell == "X":
                        block = Turtle()
                        block.shape("square")
                        block.color("green")
                        block.penup()
                        block.shapesize(stretch_wid=0.9, stretch_len=0.9)

                        block.goto(
                            start_x + col_index * block_size,
                            barrier_y - row_index * block_size
                        )

                        self.blocks.append(block)

    def remove_block(self, block):
        block.hideturtle()
        self.blocks.remove(block)