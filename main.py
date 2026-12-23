from splitter import split_hemistichs
import patterns
import normalizer
import meters

def main():
    poem = input("أدخل البيت الشعري: ")
    try:
        first, second = split_hemistichs(poem)
        firstPattern=patterns.patterns(normalizer.normalizing(first))
        secondPattern=patterns.patterns(normalizer.normalizing(second))
        label=meters.match_meter(firstPattern,secondPattern,meters.meters,meters.names)
        if not label:
            firstPattern = patterns.patterns(normalizer.normalizing(first), True)
            secondPattern = patterns.patterns(normalizer.normalizing(second))
            label = meters.match_meter(firstPattern, secondPattern, meters.meters, meters.names)
        if not label:
            firstPattern = patterns.patterns(normalizer.normalizing(first))
            secondPattern = patterns.patterns(normalizer.normalizing(second), True)   
            label = meters.match_meter(firstPattern, secondPattern, meters.meters, meters.names)     
        if not label:
            firstPattern = patterns.patterns(normalizer.normalizing(first), True)
            secondPattern = patterns.patterns(normalizer.normalizing(second), True)
            label = meters.match_meter(firstPattern, secondPattern, meters.meters, meters.names)
        if len(label)==1:
            print(f"البيت الشعري على بحر {label[0]} ")
        elif len(label)>1:
            print("يحتمل أن يكون البيت على بحر "+ " أو ".join(label))
        else:
            print("البيت الشعري لا يطابق أيا من البحور الأربعة المتوفرة")
            for word in f"{first} {second}".split():
                if not any("\u064B" <= c <= "\u0652" for c in word) and any("\u0621" <= c <= "\u064A" for c in word):
                    print(f"الكلمة «{word}» بلا تشكيل")

    except ValueError as e:
        print(e)
    
if __name__ == "__main__":

    main()