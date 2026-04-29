import java.util.*;

public class GreenAuditor {
    public static void main(String[] args) {
        if (args.length == 0) {
            System.out.println("GreenScore:0\nRiskScore:0");
            return;
        }
        String text = args[0].toLowerCase();
        String[] greenTerms = {"renewable", "sustainable", "carbon neutral", "solar"};
        String[] riskTerms = {"coal", "fossil", "offset", "petroleum"};

        long green = Arrays.stream(greenTerms).filter(text::contains).count();
        long risk = Arrays.stream(riskTerms).filter(text::contains).count();

        System.out.println("GreenScore:" + (green * 25));
        System.out.println("RiskScore:" + (risk * 25));
    }
}