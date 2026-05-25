import { View, Text, StyleSheet } from 'react-native';

export default function ChooseAccountScreen() {
  return (
    <View style={styles.container}>
      <Text>Choose Account</Text>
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