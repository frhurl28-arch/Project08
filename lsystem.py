'''Freya Hurlburt
CS151 F2025
10/29/2025
lsystem.py'''

#version 2
import sys

class Lsystem:

    def __init__(self, filename=None):
        self.base = ''
        self.rules = []
        if filename != None:
            self.read(filename)

    def getBase(self):
        return self.base
    
    def setBase(self,b):
        self.base = b

    def getRule(self, idx):
        return self.rules[idx:]
    
    def addRule(self, newrule):
        self.rules.append(newrule)

    def numRules(self):
        return len(self.rules)
    
    def read( self, filename ):
        self.rules = []
        fp = open(filename, "r")
        lines = fp.readlines()

        for line in lines:
            line = line.strip()
            words = line.split()
            # if line == '':
            #     pass
            if words[0] == 'base':
                self.setBase( words[1])
            elif words[0] == 'rule' :
                self.addRule([words[1], words[2]])
                
        print(self.rules)

        fp.close()
        
    def replace(self,istring):
        tstring = ""
        for c in istring:
            found = False
            for rule in self.rules:
                if str(rule[0]) == c :
                    tstring += rule[1]
                    found = True
                    break
                if found == False:
                    tstring += c
        return tstring

    def buildString(self, iterations):
        nstring = self.base
        for i in range(iterations):
            nstring = self.replace(nstring)
        return nstring


def main(argv):

    if len(argv) < 2:
        print('Usage: lsystem.py <filename>')
        exit()

    filename = argv[1]
    iterations = 2

    lsys = Lsystem()

    lsys.read( filename )

    print( lsys )
    print( lsys.getBase() )
    for i in range( lsys.numRules() ):
        rule = lsys.getRule(i)
        print( str(rule[0][0]) +' -> ' + str(rule[0][1]) )

    lstr = lsys.buildString( iterations )
    print( lstr )

    return

#Issue as of now is that it is printing values way too many times

if __name__ == "__main__":
    main(sys.argv)


