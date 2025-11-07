'''Freya Hurlburt
CS151 F2025
10/29/2025
arrangement.py'''

import lsystemplswork as ls
import turtle_interpreter as ti

#import turtle


def main():

    tree = ls.Lsystem('systemFL.txt')
    tstr = tree.buildString(4)

    # square = ls.Lsystem('square.txt')
    # sqstr = square.buildString(1)

    sx = 800
    sy = 500
    turt = ti.TurtleInterpreter(sx,sy)

    #turtle.tracer(True)

    # turt.setColor('blue',"pink")
    # turt.place(400,-400,90)
    # turt.drawString(sqstr,200,90)


    turt.place(10,-50,90)
    turt.setColor('brown')
    turt.drawString(tstr,3,20)


    turt.hold()

main()
    