'''Freya Hurlburt
CS151 F2025
10/29/2025
lsystem.py'''

#version 2
import sys

class Lsystem:

    def __init__(self, filename=None):
        self.base = ""
        self.rules = []
        if filename != None:
            self.read(filename)

    def getBase(self):
        return self.base
    
    def setBase(self,b):
        self.base = b

    def getRule(self,idx):
        return self.rules[1][idx]
    
    def addRule(self, newrule):
        self.rules.append(newrule)

    def numRules(self):
        return len(self.rules)
    
    def read(self,filename):
        self.rules = []
        fp = open(filename,"r")
        lines = fp.readlines()
        fp.close()
        for line in lines:
            line = line.strip()
            words = line.split()
            if words[0] == 'base':
                self.setBase(words[1])
            elif words[0] =='rule':
                #self.addRule([words[1],words[2]])
                self.addRule(words[1:])
        print(self.rules)
        return self.rules
        #fp.close()
    
    def replace(self, istring):
        tstring = ""
        for c in istring:
            found = False
            for rule in self.rules:
                if str(rule[0]) == c:
                    tstring+= rule[1]
                    found = True
                    break
                if found == False:
                    tstring += c

        return tstring
    
    def buildString(self, iterations):
        nstring = self.getBase()
        symbol,replacement = self.getRule(0)
        #replacement = self.getRule(1)
        for i in range(iterations):
            nstring = nstring.replace(symbol,replacement)
            #look here
        return nstring
    
