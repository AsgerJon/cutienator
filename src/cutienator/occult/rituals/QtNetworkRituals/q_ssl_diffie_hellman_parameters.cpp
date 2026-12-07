//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qssldiffiehellmanparameters.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtNetwork/qtnetworkglobal.h>
#if QT_CONFIG(ssl)
#if !defined(QT_NO_SSL)
#include <QtNetwork/qssldiffiehellmanparameters.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qdebug.h>

//  QSslDiffieHellmanParameters
//      QSslDiffieHellmanParameters::defaultParameters()
extern "C" Q_DECL_EXPORT
QSslDiffieHellmanParameters *ritual_ZN27QSslDiffieHellmanParameters17defaultParametersEv() {
  return new QSslDiffieHellmanParameters(
      QSslDiffieHellmanParameters::defaultParameters());
}

//  QSslDiffieHellmanParameters::QSslDiffieHellmanParameters()
extern "C" Q_DECL_EXPORT
QSslDiffieHellmanParameters *ritual_ZN27QSslDiffieHellmanParametersC1Ev() {
  return new QSslDiffieHellmanParameters();
}

//  QSslDiffieHellmanParameters::QSslDiffieHellmanParameters(const
//      QSslDiffieHellmanParameters &other)
extern "C" Q_DECL_EXPORT
QSslDiffieHellmanParameters *ritual_ZN27QSslDiffieHellmanParametersC1ERKS_(
    const QSslDiffieHellmanParameters *other) {
  return new QSslDiffieHellmanParameters(*other);
}

//  QSslDiffieHellmanParameters::QSslDiffieHellmanParameters(QSslDiffieHellma
//      nParameters &&other)
extern "C" Q_DECL_EXPORT
QSslDiffieHellmanParameters *ritual_ZN27QSslDiffieHellmanParametersC1EOS_(
    QSslDiffieHellmanParameters *other) {
  return new QSslDiffieHellmanParameters(std::move(*other));
}

//  QSslDiffieHellmanParameters::~QSslDiffieHellmanParameters()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSslDiffieHellmanParametersD1Ev(
    QSslDiffieHellmanParameters *self) {
  delete self;
}

//  QSslDiffieHellmanParameters &QSslDiffieHellmanParameters::operator=(const
//      QSslDiffieHellmanParameters &other)
extern "C" Q_DECL_EXPORT
QSslDiffieHellmanParameters *ritual_ZN27QSslDiffieHellmanParametersaSERKS_(
    QSslDiffieHellmanParameters *self,
    const QSslDiffieHellmanParameters *other) {
  return &(self->operator=(*other));
}

//  QSslDiffieHellmanParameters
//      &QSslDiffieHellmanParameters::operator=(QSslDiffieHellmanParameters
//      &&other)
extern "C" Q_DECL_EXPORT
QSslDiffieHellmanParameters *ritual_ZN27QSslDiffieHellmanParametersaSEOS_(
    QSslDiffieHellmanParameters *self,
    QSslDiffieHellmanParameters *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QSslDiffieHellmanParameters::swap(QSslDiffieHellmanParameters
//      &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSslDiffieHellmanParameters4swapERS_(
    QSslDiffieHellmanParameters *self,
    QSslDiffieHellmanParameters *other) {
  self->swap(*other);
}

//  QSslDiffieHellmanParameters
//      QSslDiffieHellmanParameters::fromEncoded(const QByteArray &encoded,
//      QSsl::EncodingFormat format)
extern "C" Q_DECL_EXPORT
QSslDiffieHellmanParameters *ritual_ZN27QSslDiffieHellmanParameters11fromEncodedERK10QByteArrayN4QSsl14EncodingFormatE(
    const QByteArray *encoded,
    QSsl::EncodingFormat format) {
  return new QSslDiffieHellmanParameters(
      QSslDiffieHellmanParameters::fromEncoded(
          *encoded,
          format));
}

//  QSslDiffieHellmanParameters
//      QSslDiffieHellmanParameters::fromEncoded(QIODevice *device,
//      QSsl::EncodingFormat format)
extern "C" Q_DECL_EXPORT
QSslDiffieHellmanParameters *ritual_ZN27QSslDiffieHellmanParameters11fromEncodedEP9QIODeviceN4QSsl14EncodingFormatE(
    QIODevice *device,
    QSsl::EncodingFormat format) {
  return new QSslDiffieHellmanParameters(
      QSslDiffieHellmanParameters::fromEncoded(
          device,
          format));
}

//  bool QSslDiffieHellmanParameters::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QSslDiffieHellmanParameters7isEmptyEv(
    const QSslDiffieHellmanParameters *self) {
  return self->isEmpty();
}

//  bool QSslDiffieHellmanParameters::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QSslDiffieHellmanParameters7isValidEv(
    const QSslDiffieHellmanParameters *self) {
  return self->isValid();
}

//  Error QSslDiffieHellmanParameters::error() const
extern "C" Q_DECL_EXPORT
QSslDiffieHellmanParameters::Error ritual_ZNK27QSslDiffieHellmanParameters5errorEv(
    const QSslDiffieHellmanParameters *self) {
  return self->error();
}

//  QString QSslDiffieHellmanParameters::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK27QSslDiffieHellmanParameters11errorStringEv(
    const QSslDiffieHellmanParameters *self) {
  return new QString(self->errorString());
}

//  bool QSslDiffieHellmanParameters::isEqual(const
//      QSslDiffieHellmanParameters &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QSslDiffieHellmanParameters7isEqualERKS_(
    const QSslDiffieHellmanParameters *self,
    const QSslDiffieHellmanParameters *other) {
  return self->isEqual(*other);
}

//  bool operator==(const QSslDiffieHellmanParameters &lhs, const
//      QSslDiffieHellmanParameters &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK27QSslDiffieHellmanParametersS1_(
    const QSslDiffieHellmanParameters *lhs,
    const QSslDiffieHellmanParameters *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QSslDiffieHellmanParameters &lhs, const
//      QSslDiffieHellmanParameters &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK27QSslDiffieHellmanParametersS1_(
    const QSslDiffieHellmanParameters *lhs,
    const QSslDiffieHellmanParameters *rhs) {
  return operator!=(*lhs, *rhs);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug debug, const QSslDiffieHellmanParameters
//      &dhparam)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK27QSslDiffieHellmanParameters(
    const QDebug *debug,
    const QSslDiffieHellmanParameters *dhparam) {
  return new QDebug(operator<<(*debug, *dhparam));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#endif  // !defined(QT_NO_SSL)
#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(ssl)
#if !defined(QT_NO_SSL)

//  reads the data member QSslDiffieHellmanParametersPrivate *
//      QSslDiffieHellmanParameters::d
extern "C" Q_DECL_EXPORT
QSslDiffieHellmanParametersPrivate *ritual_get_27QSslDiffieHellmanParameters1d(
    QSslDiffieHellmanParameters *self) {
  return self->d;
}

//  writes the data member QSslDiffieHellmanParametersPrivate *
//      QSslDiffieHellmanParameters::d
extern "C" Q_DECL_EXPORT
void ritual_set_27QSslDiffieHellmanParameters1d(
    QSslDiffieHellmanParameters *self,
    QSslDiffieHellmanParametersPrivate *value) {
  self->d = value;
}

#endif  // !defined(QT_NO_SSL)
#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(ssl)
#if !defined(QT_NO_SSL)

//  the QMetaType of QSslDiffieHellmanParameters, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSslDiffieHellmanParameters() {
  return new QMetaType(QMetaType::fromType<QSslDiffieHellmanParameters>());
}

#endif  // !defined(QT_NO_SSL)
#endif  // QT_CONFIG(ssl)
