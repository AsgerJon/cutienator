//  Written by dev_tooling.RitualGenerator from the records of
//  QtShaderTools/6.12.0/QtShaderTools/private/qspirvshaderremap_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtShaderTools/QtShaderTools>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtShaderTools/private/qspirvshaderremap_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>

//  QByteArray QSpirvShaderRemapper::remap(const QByteArray &ir,
//      QSpirvShader::RemapFlags flags)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN20QSpirvShaderRemapper5remapERK10QByteArray6QFlagsIN12QSpirvShader9RemapFlagEE(
    QSpirvShaderRemapper *self,
    const QByteArray *ir,
    int flags) {
  return new QByteArray(
      self->remap(
          *ir,
          QFlags<QSpirvShader::RemapFlag>::fromInt(flags)));
}

//  QString QSpirvShaderRemapper::errorMessage() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QSpirvShaderRemapper12errorMessageEv(
    const QSpirvShaderRemapper *self) {
  return new QString(self->errorMessage());
}

//  void QSpirvShaderRemapper::remapErrorHandler(const std::string &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSpirvShaderRemapper17remapErrorHandlerERKNSt7__cxx1112basic_stringIcSt11char_traitsIcESaIcEEE(
    QSpirvShaderRemapper *self,
    const std::string *s) {
  self->remapErrorHandler(*s);
}

//  void QSpirvShaderRemapper::remapLogHandler(const std::string &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSpirvShaderRemapper15remapLogHandlerERKNSt7__cxx1112basic_stringIcSt11char_traitsIcESaIcEEE(
    QSpirvShaderRemapper *self,
    const std::string *s) {
  self->remapLogHandler(*s);
}

//  QSpirvShaderRemapper::~QSpirvShaderRemapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSpirvShaderRemapperD1Ev(QSpirvShaderRemapper *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSpirvShaderRemapper::QSpirvShaderRemapper()
extern "C" Q_DECL_EXPORT
QSpirvShaderRemapper *ritual_ZN20QSpirvShaderRemapperC1Ev() {
  return new QSpirvShaderRemapper();
}

//  QSpirvShaderRemapper::QSpirvShaderRemapper(const QSpirvShaderRemapper
//      &other)
extern "C" Q_DECL_EXPORT
QSpirvShaderRemapper *ritual_ZN20QSpirvShaderRemapperC1ERKS_(
    const QSpirvShaderRemapper *other) {
  return new QSpirvShaderRemapper(*other);
}

//  reads the data member QString QSpirvShaderRemapper::remapErrorMsg
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QSpirvShaderRemapper13remapErrorMsg(
    QSpirvShaderRemapper *self) {
  return new QString(self->remapErrorMsg);
}

//  writes the data member QString QSpirvShaderRemapper::remapErrorMsg
extern "C" Q_DECL_EXPORT
void ritual_set_20QSpirvShaderRemapper13remapErrorMsg(
    QSpirvShaderRemapper *self,
    const QString *value) {
  self->remapErrorMsg = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSpirvShaderRemapper, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSpirvShaderRemapper() {
  return new QMetaType(QMetaType::fromType<QSpirvShaderRemapper>());
}
