import { useEffect, useRef } from 'react';
import {
  View, Text, StyleSheet, Animated, StatusBar, Dimensions
} from 'react-native';
import { COLORS } from '../../constants/colors';

const { width } = Dimensions.get('window');

export default function SplashScreen({ navigation }) {
  const progressAnim = useRef(new Animated.Value(0)).current;
  const fadeAnim = useRef(new Animated.Value(0)).current;

  useEffect(() => {
    // Fade in
    Animated.timing(fadeAnim, {
      toValue: 1,
      duration: 800,
      useNativeDriver: true,
    }).start();

    // Barre de progression
    Animated.timing(progressAnim, {
      toValue: 1,
      duration: 2500,
      useNativeDriver: false,
    }).start();

    // Naviguer vers Onboarding après 3 secondes
    const timer = setTimeout(() => {
      navigation.replace('Onboarding');
    }, 3000);

    return () => clearTimeout(timer);
  }, []);

  return (
    <View style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor="#EAF4FB" />

      <Animated.View style={[styles.content, { opacity: fadeAnim }]}>

        {/* Logo Card */}
        <View style={styles.logoCard}>
          <View style={styles.logoIcon}>
            <Text style={styles.logoEmoji}>🔗</Text>
          </View>
          <Text style={styles.logoTextTogo}>TOGO</Text>
          <Text style={styles.logoTextArtisan}>ARTISAN</Text>
          <Text style={styles.logoTextConnect}>CONNECT</Text>
        </View>

        {/* Slogan */}
        <Text style={styles.slogan}>
          ARTISANAT • QUALITÉ • TOGO
        </Text>

        {/* Barre de progression */}
        <View style={styles.progressContainer}>
          <Animated.View
            style={[
              styles.progressBar,
              {
                width: progressAnim.interpolate({
                  inputRange: [0, 1],
                  outputRange: ['0%', '100%'],
                }),
              },
            ]}
          />
        </View>
        <Text style={styles.loadingText}>Initialisation sécurisée...</Text>

      </Animated.View>

      {/* Footer */}
      <Text style={styles.footer}>
        Propulsé par la Chambre des Métiers du Togo
      </Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#EAF4FB',
    alignItems: 'center',
    justifyContent: 'center',
  },
  content: {
    alignItems: 'center',
    flex: 1,
    justifyContent: 'center',
  },
  logoCard: {
    backgroundColor: '#F0F7FF',
    borderRadius: 20,
    padding: 30,
    alignItems: 'center',
    marginBottom: 40,
    width: width * 0.6,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.08,
    shadowRadius: 8,
    elevation: 3,
  },
  logoIcon: {
    marginBottom: 10,
  },
  logoEmoji: {
    fontSize: 40,
  },
  logoTextTogo: {
    fontSize: 22,
    fontWeight: '900',
    color: COLORS.primary,
    letterSpacing: 2,
  },
  logoTextArtisan: {
    fontSize: 22,
    fontWeight: '900',
    color: COLORS.primary,
    letterSpacing: 2,
  },
  logoTextConnect: {
    fontSize: 22,
    fontWeight: '900',
    color: COLORS.secondary,
    letterSpacing: 2,
  },
  slogan: {
    fontSize: 13,
    color: COLORS.secondary,
    letterSpacing: 2,
    fontWeight: '600',
    marginBottom: 30,
  },
  progressContainer: {
    width: width * 0.4,
    height: 4,
    backgroundColor: '#D6E8F5',
    borderRadius: 2,
    overflow: 'hidden',
    marginBottom: 10,
  },
  progressBar: {
    height: '100%',
    backgroundColor: COLORS.primary,
    borderRadius: 2,
  },
  loadingText: {
    fontSize: 12,
    color: COLORS.textGrey,
    marginTop: 4,
  },
  footer: {
    fontSize: 11,
    color: COLORS.textGrey,
    marginBottom: 30,
    textAlign: 'center',
  },
});