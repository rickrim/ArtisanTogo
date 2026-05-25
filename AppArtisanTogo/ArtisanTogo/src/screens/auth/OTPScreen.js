import { View, Text, StyleSheet } from 'react-native';

export default function OTPScreen() {
  return (
    <View style={styles.container}>
      <Text>OTP</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
});