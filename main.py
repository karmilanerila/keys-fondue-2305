import os
ENTRY = 'You preheated us to 425 at 6:42, Linda, and the timer just gave us eleven minutes before we become fondue.'
def main():
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt','w',encoding='utf-8').write(ENTRY+'\n')
if __name__=='__main__':
    main()
