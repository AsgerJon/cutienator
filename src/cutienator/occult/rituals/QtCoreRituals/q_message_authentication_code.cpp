//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmessageauthenticationcode.h, Qt 6.12.0. Changes made here are
//  lost, save ritual_cute_mac_hash_into and ritual_cute_mac_hash_into_parts,
//  for QMessageAuthenticationCode.hashInto, written by hand on 2026-12-06
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qmessageauthenticationcode.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qbytearray.h>
#include <QtCore/QByteArrayView>
#include <QtCore/QSpan>
#include <QtCore/qvarlengtharray.h>
#include <cstddef>

//  QMessageAuthenticationCode::QMessageAuthenticationCode(QCryptographicHash
//      ::Algorithm method, QByteArrayView key)
extern "C" Q_DECL_EXPORT
QMessageAuthenticationCode *ritual_ZN26QMessageAuthenticationCodeC1EN18QCryptographicHash9AlgorithmE14QByteArrayView(
    QCryptographicHash::Algorithm method,
    const QByteArrayView *key) {
  return new QMessageAuthenticationCode(method, *key);
}

//  QMessageAuthenticationCode::QMessageAuthenticationCode(QMessageAuthentica
//      tionCode &&other)
extern "C" Q_DECL_EXPORT
QMessageAuthenticationCode *ritual_ZN26QMessageAuthenticationCodeC1EOS_(
    QMessageAuthenticationCode *other) {
  return new QMessageAuthenticationCode(std::move(*other));
}

//  QMessageAuthenticationCode::~QMessageAuthenticationCode()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QMessageAuthenticationCodeD1Ev(
    QMessageAuthenticationCode *self) {
  delete self;
}

//  QMessageAuthenticationCode
//      &QMessageAuthenticationCode::operator=(QMessageAuthenticationCode
//      &&other)
extern "C" Q_DECL_EXPORT
QMessageAuthenticationCode *ritual_ZN26QMessageAuthenticationCodeaSEOS_(
    QMessageAuthenticationCode *self,
    QMessageAuthenticationCode *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QMessageAuthenticationCode::swap(QMessageAuthenticationCode &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QMessageAuthenticationCode4swapERS_(
    QMessageAuthenticationCode *self,
    QMessageAuthenticationCode *other) {
  self->swap(*other);
}

//  void QMessageAuthenticationCode::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QMessageAuthenticationCode5resetEv(
    QMessageAuthenticationCode *self) {
  self->reset();
}

//  void QMessageAuthenticationCode::setKey(QByteArrayView key)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QMessageAuthenticationCode6setKeyE14QByteArrayView(
    QMessageAuthenticationCode *self,
    const QByteArrayView *key) {
  self->setKey(*key);
}

//  void QMessageAuthenticationCode::addData(const char *data, qsizetype
//      length)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QMessageAuthenticationCode7addDataEPKcx(
    QMessageAuthenticationCode *self,
    const char *data,
    qsizetype length) {
  self->addData(data, length);
}

//  void QMessageAuthenticationCode::addData(QByteArrayView data)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QMessageAuthenticationCode7addDataE14QByteArrayView(
    QMessageAuthenticationCode *self,
    const QByteArrayView *data) {
  self->addData(*data);
}

//  bool QMessageAuthenticationCode::addData(QIODevice *device)
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QMessageAuthenticationCode7addDataEP9QIODevice(
    QMessageAuthenticationCode *self,
    QIODevice *device) {
  return self->addData(device);
}

//  QByteArrayView QMessageAuthenticationCode::resultView() const
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZNK26QMessageAuthenticationCode10resultViewEv(
    const QMessageAuthenticationCode *self) {
  return new QByteArrayView(self->resultView());
}

//  QByteArray QMessageAuthenticationCode::result() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK26QMessageAuthenticationCode6resultEv(
    const QMessageAuthenticationCode *self) {
  return new QByteArray(self->result());
}

//  QByteArray QMessageAuthenticationCode::hash(QByteArrayView message,
//      QByteArrayView key, QCryptographicHash::Algorithm method)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN26QMessageAuthenticationCode4hashE14QByteArrayViewS0_N18QCryptographicHash9AlgorithmE(
    const QByteArrayView *message,
    const QByteArrayView *key,
    QCryptographicHash::Algorithm method) {
  return new QByteArray(
      QMessageAuthenticationCode::hash(
          *message,
          *key,
          method));
}

//  QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<char> buffer,
//      QByteArrayView message, QByteArrayView key,
//      QCryptographicHash::Algorithm method)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN26QMessageAuthenticationCode8hashIntoE5QSpanIcLm18446744073709551615EE14QByteArrayViewS2_N18QCryptographicHash9AlgorithmE(
    const QSpan<char> *buffer,
    const QByteArrayView *message,
    const QByteArrayView *key,
    QCryptographicHash::Algorithm method) {
  return new QByteArrayView(
      QMessageAuthenticationCode::hashInto(
          *buffer,
          *message,
          *key,
          method));
}

//  QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<uchar> buffer,
//      QByteArrayView message, QByteArrayView key,
//      QCryptographicHash::Algorithm method)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN26QMessageAuthenticationCode8hashIntoE5QSpanIhLm18446744073709551615EE14QByteArrayViewS2_N18QCryptographicHash9AlgorithmE(
    const QSpan<uchar> *buffer,
    const QByteArrayView *message,
    const QByteArrayView *key,
    QCryptographicHash::Algorithm method) {
  return new QByteArrayView(
      QMessageAuthenticationCode::hashInto(
          *buffer,
          *message,
          *key,
          method));
}

//  QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<std::byte>
//      buffer, QByteArrayView message, QByteArrayView key,
//      QCryptographicHash::Algorithm method)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN26QMessageAuthenticationCode8hashIntoE5QSpanISt4byteLm18446744073709551615EE14QByteArrayViewS3_N18QCryptographicHash9AlgorithmE(
    const QSpan<std::byte> *buffer,
    const QByteArrayView *message,
    const QByteArrayView *key,
    QCryptographicHash::Algorithm method) {
  return new QByteArrayView(
      QMessageAuthenticationCode::hashInto(
          *buffer,
          *message,
          *key,
          method));
}

//  QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<char> buffer,
//      QSpan<const QByteArrayView> messageParts, QByteArrayView key,
//      QCryptographicHash::Algorithm method)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN26QMessageAuthenticationCode8hashIntoE5QSpanIcLm18446744073709551615EES0_IK14QByteArrayViewLm18446744073709551615EES2_N18QCryptographicHash9AlgorithmE(
    const QSpan<char> *buffer,
    const QSpan<const QByteArrayView> *messageParts,
    const QByteArrayView *key,
    QCryptographicHash::Algorithm method) {
  return new QByteArrayView(
      QMessageAuthenticationCode::hashInto(
          *buffer,
          *messageParts,
          *key,
          method));
}

//  QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<uchar> buffer,
//      QSpan<const QByteArrayView> messageParts, QByteArrayView key,
//      QCryptographicHash::Algorithm method)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN26QMessageAuthenticationCode8hashIntoE5QSpanIhLm18446744073709551615EES0_IK14QByteArrayViewLm18446744073709551615EES2_N18QCryptographicHash9AlgorithmE(
    const QSpan<uchar> *buffer,
    const QSpan<const QByteArrayView> *messageParts,
    const QByteArrayView *key,
    QCryptographicHash::Algorithm method) {
  return new QByteArrayView(
      QMessageAuthenticationCode::hashInto(
          *buffer,
          *messageParts,
          *key,
          method));
}

//  QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<std::byte>
//      buffer, QSpan<const QByteArrayView> message, QByteArrayView key,
//      QCryptographicHash::Algorithm method)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN26QMessageAuthenticationCode8hashIntoE5QSpanISt4byteLm18446744073709551615EES0_IK14QByteArrayViewLm18446744073709551615EES3_N18QCryptographicHash9AlgorithmE(
    const QSpan<std::byte> *buffer,
    const QSpan<const QByteArrayView> *message,
    const QByteArrayView *key,
    QCryptographicHash::Algorithm method) {
  return new QByteArrayView(
      QMessageAuthenticationCode::hashInto(
          *buffer,
          *message,
          *key,
          method));
}

//  Added by hand on 2026-12-06, for QMessageAuthenticationCode.hashInto
//  with one message. The rituals above take a QSpan by its address, and
//  Python makes no QSpan: here Python hands the memory Qt writes as where
//  it begins and its size, and Qt's span of it is made here. Qt's forms of
//  'char' and 'uchar' make the same span of 'std::byte' of it, by
//  as_writable_bytes, and call the form of 'std::byte', as this does.
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_cute_mac_hash_into(
    void *buffer,
    qsizetype size,
    const QByteArrayView *message,
    const QByteArrayView *key,
    QCryptographicHash::Algorithm method) {
  return new QByteArrayView(
      QMessageAuthenticationCode::hashInto(
          QSpan<std::byte>(static_cast<std::byte *>(buffer), size),
          *message,
          *key,
          method));
}

//  Added by hand on 2026-12-06, for QMessageAuthenticationCode.hashInto
//  with the message in parts. The memory Qt writes comes as in
//  ritual_cute_mac_hash_into; the parts come as the addresses of the
//  QByteArrayView objects of Python and their count, copied here into one
//  row, as Qt's QSpan<const QByteArrayView> reads them. A copy of a view
//  copies no bytes: each still shows the bytes Python holds for the call.
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_cute_mac_hash_into_parts(
    void *buffer,
    qsizetype size,
    const QByteArrayView *const *parts,
    qsizetype count,
    const QByteArrayView *key,
    QCryptographicHash::Algorithm method) {
  QVarLengthArray<QByteArrayView, 8> copies;
  for (qsizetype i = 0; i < count; ++i)
    copies.append(*parts[i]);
  return new QByteArrayView(
      QMessageAuthenticationCode::hashInto(
          QSpan<std::byte>(static_cast<std::byte *>(buffer), size),
          QSpan<const QByteArrayView>(copies.constData(), copies.size()),
          *key,
          method));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QMessageAuthenticationCodePrivate *
//      QMessageAuthenticationCode::d
extern "C" Q_DECL_EXPORT
QMessageAuthenticationCodePrivate *ritual_get_26QMessageAuthenticationCode1d(
    QMessageAuthenticationCode *self) {
  return self->d;
}

//  writes the data member QMessageAuthenticationCodePrivate *
//      QMessageAuthenticationCode::d
extern "C" Q_DECL_EXPORT
void ritual_set_26QMessageAuthenticationCode1d(
    QMessageAuthenticationCode *self,
    QMessageAuthenticationCodePrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMessageAuthenticationCode, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMessageAuthenticationCode() {
  return new QMetaType(QMetaType::fromType<QMessageAuthenticationCode>());
}
