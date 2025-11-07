'''Freya Hurlburt
CS 151 F2025
10/25/2025
abstract23.py
'''

import turtle as t
import sys
import lsystem as ls
import turtle_interpreter as ti

def goto(x,y):
    '''simple function making it so that the turtle
    goes to x,y and picks pen up and down'''
    t.penup()
    t.goto(x,y)
    t.pendown()


def main(argv,dist,angle):
    '''function to draw an abstract pattern out of 3 lsystems
    parameters:
    argv: sys.argv - calls specified file
    dist: int value controlling how far each F character goes
    angle: int value controlling the angle of each -/+ character
    '''
    #making sure there's enough arguments in the terminal
    if len(argv) < 3:
        print("usage: %s <lsystem filename> <distance> <angle>" % (argv[0]))
        exit()

    #creating lsystems and assinging to objects
    lsys = ls.createLsystemFromFile(argv[1])
    lsys2= ls.createLsystemFromFile(argv[2])
    lsys3 = ls.createLsystemFromFile(argv[3])
    lstr = ls.buildString(lsys, 4)
    lstr2= ls.buildString(lsys2,3)
    lstr3= ls.buildString(lsys3,3)
    
    t.setup(500,500)
    t.tracer(False)

    #drawing all lystems
    goto(0,0)
    t.setheading(95)
    ti.drawString(lstr,dist,angle)

    goto(100,100)
    t.setheading(120)
    ti.drawString(lstr2,5,90)

    goto(-90,100)
    t.setheading(35)
    ti.drawString(lstr2,5,90)

    goto(100,40)
    t.setheading(30)
    ti.drawString(lstr3,10,20)

    goto(0,100)
    t.setheading(90)
    ti.drawString(lstr3,10,20)

    goto(-100,50)
    t.setheading(140)
    ti.drawString(lstr3,10,20)

    #holds screen open until click or 'q'
    ti.hold()


if __name__ == "__main__":
    main(sys.argv,10,60)

    #to call in terminal use:
    #python3 abstract23.py project7_1.txt project7_2.txt project7_3.txt
