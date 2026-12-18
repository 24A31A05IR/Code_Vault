class Solution {
    public int finalPositionOfSnake(int n, List<String> commands) 
    { int i = 0;
      int j =0;
      for(String val :commands)
      {
        if(val.equals("DOWN"))
        {
            i ++;
        }
        else if(val.equals("UP"))
        {
            i --;
        }
        else if(val.equals( "RIGHT"))
        {
            j++;
        }
        else
        {
            j--;
        }    
      }
    return (i * n) + j;
        
    }
}