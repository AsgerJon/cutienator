//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qdtls.h, Qt 6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#if QT_CONFIG(dtls) && QT_CONFIG(ssl)
#if QT_CONFIG(dtls)
#include <QtNetwork/qdtls.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetatype.h>

//  QDtlsClientVerifier::GeneratorParameters::GeneratorParameters()
extern "C" Q_DECL_EXPORT
QDtlsClientVerifier::GeneratorParameters *ritual_ZN19QDtlsClientVerifier19GeneratorParametersC1Ev() {
  return new QDtlsClientVerifier::GeneratorParameters();
}

//  QDtlsClientVerifier::GeneratorParameters::GeneratorParameters(QCryptograp
//      hicHash::Algorithm a, const QByteArray &s)
extern "C" Q_DECL_EXPORT
QDtlsClientVerifier::GeneratorParameters *ritual_ZN19QDtlsClientVerifier19GeneratorParametersC1EN18QCryptographicHash9AlgorithmERK10QByteArray(
    QCryptographicHash::Algorithm a,
    const QByteArray *s) {
  return new QDtlsClientVerifier::GeneratorParameters(a, *s);
}

//  QDtlsClientVerifier::GeneratorParameters::GeneratorParameters(const
//      QDtlsClientVerifier::GeneratorParameters &other)
extern "C" Q_DECL_EXPORT
QDtlsClientVerifier::GeneratorParameters *ritual_ZN19QDtlsClientVerifier19GeneratorParametersC1ERKS0_(
    const QDtlsClientVerifier::GeneratorParameters *other) {
  return new QDtlsClientVerifier::GeneratorParameters(*other);
}

//  QDtlsClientVerifier::GeneratorParameters::~GeneratorParameters()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDtlsClientVerifier19GeneratorParametersD1Ev(
    QDtlsClientVerifier::GeneratorParameters *self) {
  delete self;
}

//  reads the data member QCryptographicHash::Algorithm
//      QDtlsClientVerifier::GeneratorParameters::hash
extern "C" Q_DECL_EXPORT
QCryptographicHash::Algorithm ritual_get_19QDtlsClientVerifier19GeneratorParameters4hash(
    QDtlsClientVerifier::GeneratorParameters *self) {
  return self->hash;
}

//  writes the data member QCryptographicHash::Algorithm
//      QDtlsClientVerifier::GeneratorParameters::hash
extern "C" Q_DECL_EXPORT
void ritual_set_19QDtlsClientVerifier19GeneratorParameters4hash(
    QDtlsClientVerifier::GeneratorParameters *self,
    QCryptographicHash::Algorithm value) {
  self->hash = value;
}

//  reads the data member QByteArray
//      QDtlsClientVerifier::GeneratorParameters::secret
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QDtlsClientVerifier19GeneratorParameters6secret(
    QDtlsClientVerifier::GeneratorParameters *self) {
  return &self->secret;
}

//  writes the data member QByteArray
//      QDtlsClientVerifier::GeneratorParameters::secret
extern "C" Q_DECL_EXPORT
void ritual_set_19QDtlsClientVerifier19GeneratorParameters6secret(
    QDtlsClientVerifier::GeneratorParameters *self,
    const QByteArray *value) {
  self->secret = *value;
}

//  the QMetaType of QDtlsClientVerifier::GeneratorParameters, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDtlsClientVerifier_GeneratorParameters() {
  return new QMetaType(QMetaType::fromType<QDtlsClientVerifier::GeneratorParameters>());
}

#endif  // QT_CONFIG(dtls)
#endif  // QT_CONFIG(dtls) && QT_CONFIG(ssl)
