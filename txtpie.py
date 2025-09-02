'Harekrishna'
'txtpie by IshanMohanBishnoi'
class FileNotOpenedError(Exception):
    def __init__(self,message):
        self.message=message
        super().__init__(self.message)


class textfile:
    def __init__(self,location,mode):
        self.location=location
        self.mode=mode
        self.opened=False
        self.file_obj=None
    
    def openfile(self):
        if self.mode not in ('r','a','w','w+','r+'):
            raise SyntaxError('You have not chosen the right mode to open the file.')
        try:
            self.file_obj=open(self.location,self.mode)
            self.opened=True

        except Exception as e:
            print( f'The file was not opened due to {e}')
    
    
    def all_words(self):
        if not self.opened:
            raise FileNotOpenedError('You have not opened the file')
        if self.mode not in ('r','a','r+'):
            raise SyntaxError('You have not chosen the right mode to open the file.')
        l=set()
        try:
            for i in self.file_obj.read().split():
                if i not in l:l.add(i)
        finally:
            self.file_obj.seek(0)
        return l

    def words_count(self):
        if not self.opened:
            raise FileNotOpenedError('You have not opened the file')
        if self.mode not in ('r','a','r+'):
            raise SyntaxError('You have not chosen the right mode to open the file.')
        dic={}
        try:
            for i  in self.file_obj.read().split():
                if i not in dic:dic[i]=1
                else: dic[i]+=1
        finally:
            self.file_obj.seek(0)
        return dic
    
    def word_count(self,search):
        if not self.opened:
            raise FileNotOpenedError('You have not opened the file')
        if self.mode not in ('r','a','r+'):
            raise SyntaxError('You have not chosen the right mode to open the file.')
        words=self.words_count()
        if search in words:
            return words[search]
        else:print('The word is not in the file')
    
    def character_count(self,search):
        if not self.opened:
            raise FileNotOpenedError('You have not opened the file')
        if self.mode not in ('r','a','r+'):
            raise SyntaxError('You have not chosen the right mode to open the file.')
        var=0
        try:
            for i in self.file_obj.read():
                if i.lower() == search: var+=1
        finally:
            self.file_obj.seek(0)
            return var

    def lines_startingwith(self,search):
        if not self.opened:
            raise FileNotOpenedError('You have not opened the file')
        if self.mode not in ('r','a','r+'):
            raise SyntaxError('You have not chosen the right mode to open the file.')
        l=[]
        try:
            for i in self.file_obj.readlines():
                if i.startswith(search):
                    l.append(i)
        finally:
            self.file_obj.seek(0)
        return l
    
    def lines_endingwith(self,search):
        if not self.opened:
            raise FileNotOpenedError('You have not opened the file')
        if self.mode not in ('r','a','r+'):
            raise SyntaxError('You have not chosen the right mode to open the file.')
        l=[]
        try:
            for i in self.file_obj.readlines():
                if i.endswith(search):
                    l.append(i)
        finally:
            self.file_obj.seek(0)
        return l
    
    def category_count(self,category):
        if category.lower() not in ('vowel','consonant','number','symbol'):
            raise SyntaxError('You have only vowel,consonant,symbol and number as your option')
        wordlist=self.file_obj.read()
        l=set()
        try:
            if category.lower() =='vowel':
                for i in wordlist:
                    if i.lower() in 'aeiou':l.add(i)
            if category.lower() =='consonant':
                for i in wordlist:
                    if i.lower()  in 'bcdfghjklmnpqrstvwxyz':l.add(i)
            if category.lower() =='number':
                for i in wordlist:
                    if i in '1234567890':l.add(i)
            if category.lower() =='symbol':
                for i in wordlist:
                    if i in '''!@#$%^&*()_+-=}[]{|'\".,/?<>`~''':l.add(i)
        finally:
            self.file_obj.seek(0)
        return len(l)
    
    def writeto(self,content):
        if not self.opened:
            raise FileNotOpenedError('You have not opened the file')
        if self.mode not in ('w','a','w+'):
            raise SyntaxError('You have not chosen the right mode to open the file.')
        try:
            self.file_obj.write(content)
        except Exception as e:
            print(f'Error in writing to the file {e}')

    def no_uppercase(self):
        if not self.opened:
            raise FileNotOpenedError('You have not opened the file')
        if self.mode not in ('r','a','r+'):
            raise SyntaxError('You have not chosen the right mode to open the file.')
        var=0
        try:
            for i in self.file_obj.read():
                if i.isupper():var+=1
        finally:
            self.file_obj.seek(0)
        return var

    def no_lowercase(self):
        if not self.opened:
            raise FileNotOpenedError('You have not opened the file')
        if self.mode not in ('r','a','r+'):
            raise SyntaxError('You have not chosen the right mode to open the file.')
        var=0
        try:
            for i in self.file_obj.read():
                if i.islower():var+=1
        finally:
            self.file_obj.seek(0)
        return var


    def close_file(self):
        self.file_obj.close()
        self.opened=False
if __name__ == '__main__':
    print('you are welcome to txtpie.')