
from abc import ABC, abstractmethod


class Libraryteam(ABC):
    def __init__(self,title,ups,subject ):
        self.title=title
        self.ups=ups
        self.subject=subject

@abstractmethod
def locate(self):
    pass

class Book(Libraryteam):
    def __init__(self,title,ups,subject,isbn,auther,dds_number):
        super().__init__(title,ups,subject)
        self.isbn=isbn
        self.auther=auther
        self.dds_number=dds_number

    def locate(self):
        return f'Book:{self.title}kitob javoni{self.subject}'

class Magazine(Libraryteam):
    def __init__(self,title,ups,subject,volume,issue):
        super().__init__(title,ups,subject)
        self.volume=volume
        self.issue=issue

    def locate(self):
        return f'Magazine:{self.title}{self.volume}--{self.issue}--son'
3

class DVD(Libraryteam):
    def __init__(self,title,ups,subject,janr):
        super().__init__(title,ups,subject)
        self.janr=janr
    def locate(self):
        return f'DVD---{self.title}---janr--{self.janr}'
    