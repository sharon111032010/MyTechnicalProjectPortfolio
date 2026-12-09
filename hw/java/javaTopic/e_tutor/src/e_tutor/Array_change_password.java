package e_tutor;

public class Array_change_password {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		String a =changePassword("You are discovered!");
		System.out.print(a);
	}
	/* 題目
	 簡易替換加密是一種以「替換表」改變字母表上字母順序的加密方式，替換表就是經擾亂後的 26 個英文字母，
	 而加密的主要概念就是依照替換表將明文的每個組成字母換成替換後的字母，並以空白隔開的五個字元組來顯示。
	 舉例而言，若給定一個替換表如下：
ZEBRASCDFGHIJKLMNOPQTUVWXY
其意義即為將原本英文字母 ABCDEFGHIJKLMNOPQRSTUVWXYZ 分別對應到 ZEBRASCDFGHIJKLMNOPQTUVWXY 。
而加密之規則包含四項：
(1) 字母需全部改為大寫
(2) 忽略數字、標點符號與空白
(3) 需依替換表進行加密
(4) 五個字元為一組輸出，中間以空白隔開，若結尾不足五碼則補「 - 」字元
根據上述之規則，可得知：
若給定明文： You are discovered!
會得到密文： XLTZO ARFPB LUAOA R----   */
	static String changePassword(String inputString ){
		inputString= inputString.toUpperCase();
		String arrUpper= "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; 
		String arrPasswrd="ZEBRASCDFGHIJKLMNOPQTUVWXY";
		String outputString ="";
		for(int i =0; i<inputString.length();i++) {
			for(int j = 0 ; j<arrUpper.length();j++) {
				if(inputString.charAt(i) ==arrUpper.charAt(j)) {
//				if(Character.compare(inputString.charAt(i),arrUpper.charAt(i))==0) {
					outputString=outputString.concat(arrPasswrd.charAt(j)+"");
//					System.out.print(inputString.charAt(i) );
					break;
				}
//				if(j==25 && inputString.charAt(i)!='z') {
//					outputString=outputString.concat("");
//				}
			}
//			if(outputString.length()==5 || outputString.length()%6==0) {
			/*
			 * 2 3 4 5 ' 2 3 4 5 '
			 * A B C D ' 
			 * 加1 是因為要補齊 加上空白成ㄧ組*/
			if((outputString.length()+1)%6==0) {
				outputString=outputString.concat(" ");
			}
		}
		for(int i = 0 ;i<5-(inputString.length()%6);i++) {
//		for(int i = 0 ;i<inputString.length()%5;i++) {
			outputString=outputString.concat("-");
			
		}
		return outputString ;
	}
}
