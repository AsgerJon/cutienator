//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt's functions that belong to no class, of
//  QtNetwork: one ritual for each form.
#include <QtNetwork/qpassworddigestor.h>

//  QByteArray QPasswordDigestor::deriveKeyPbkdf1(QCryptographicHash::
//      Algorithm algorithm, const QByteArray &password, const QByteArray
//      &salt, int iterations, quint64 dkLen)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_derive_key_pbkdf1(
    int algorithm,
    const QByteArray *password,
    const QByteArray *salt,
    int iterations,
    quint64 dkLen) {
  return new QByteArray(QPasswordDigestor::deriveKeyPbkdf1(
      static_cast<QCryptographicHash::Algorithm>(algorithm),
      *password, *salt, iterations, dkLen));
}

//  QByteArray QPasswordDigestor::deriveKeyPbkdf2(QCryptographicHash::
//      Algorithm algorithm, const QByteArray &password, const QByteArray
//      &salt, int iterations, quint64 dkLen)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_derive_key_pbkdf2(
    int algorithm,
    const QByteArray *password,
    const QByteArray *salt,
    int iterations,
    quint64 dkLen) {
  return new QByteArray(QPasswordDigestor::deriveKeyPbkdf2(
      static_cast<QCryptographicHash::Algorithm>(algorithm),
      *password, *salt, iterations, dkLen));
}
