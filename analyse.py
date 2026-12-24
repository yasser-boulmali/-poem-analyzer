import meters
import splitter
import normalizer
import patterns
def analyser(poem):
  first, second = splitter.split_hemistichs(poem)
  firstnormalize=normalizer.normalizing(first)
  secondnormalize=normalizer.normalizing(second)
  label=[]
  for ch1,ch2 in (False,False),(False,True),(True,False),(True,True):
      firstPattern = patterns.patterns(firstnormalize, ch1)
      secondPattern = patterns.patterns(secondnormalize,ch2)
      label = meters.match_meter(firstPattern, secondPattern, meters.meters, meters.names)
      if label:
          break
  return label