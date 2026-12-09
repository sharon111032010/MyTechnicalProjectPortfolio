package e_tutor;


public class MainList {

	public static void main(String[] args) {
		
		ClassList headClassList=new ClassList();
//		System.out.println((headClassList));
//		System.out.println(headClassList.next);
	
//		headClassList.next=new ClassList(200);
//		ClassList a = new ClassList(100);
//		headClassList.add(a);
		
//		System.out.println(headClassList);
//		System.out.println(headClassList.next);
		
//		System.out.println(a);
		
		headClassList.add(101);
		
		
		
		
		ClassList currentClassList = headClassList;
		/* 一次性使用的存物件
		for (int i = 5; i <10; i++) {
			add(currentClassList, i);
			currentClassList=currentClassList.next;
		}
		*/
		headClassList.add(102);
		headClassList.add(333);
		headClassList.add(322);
		headClassList.add(344);
		
		headClassList.deleteInt(101);
		
		

//		ClassList head=new ClassList();
//		ClassList current = head;
//		int a= 0 ;
//		while(current.next==null) {
//			Save(current,a);
//			System.out.println("a  = " +a);
//			current.next= new ClassList();
//			current=current.next;
//			a++;
//			if (a==5) {
//				break;
//			}
//		}
//		int a=5;
		//ClassList cur=headClassList;
//		while (cur!=null) {
//			get(cur,a);
//			cur=cur.next;
//			a--;
//			if(a==0) {
//				break;
//			}
//		}
//		add(cur,5);
		getPrint(headClassList);
		
	}

	private static void getPrint(ClassList cur) {
		while (cur.next!=null) {
			System.out.println(cur.next.var);
			cur.next=cur.next.next;
		}
	}

	
	
	// 下面是最初使用的方法 不太成熟不太好用
	
	private static void add(ClassList cur, int number) {
		// TODO Auto-generated method stub
		cur.next=new ClassList(number);
		System.out.println(number);
		}

	private static void get(ClassList cur, int a) {
		// TODO Auto-generated method stub
		System.out.println(cur.var);
		System.out.println("ssssss");
		
	}
	private static void Save(ClassList current, int i) {
		// TODO Auto-generated method stub
		current.var=i;
	}

}
