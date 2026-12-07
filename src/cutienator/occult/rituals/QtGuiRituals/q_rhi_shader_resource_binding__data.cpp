//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  int QRhiShaderResourceBinding::Data::arraySize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QRhiShaderResourceBinding4Data9arraySizeEv(
    const QRhiShaderResourceBinding::Data *self) {
  return self->arraySize();
}

//  QRhiShaderResourceBinding::Data::~Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRhiShaderResourceBinding4DataD1Ev(
    QRhiShaderResourceBinding::Data *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiShaderResourceBinding::Data::Data()
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding::Data *ritual_ZN25QRhiShaderResourceBinding4DataC1Ev() {
  return new QRhiShaderResourceBinding::Data();
}

//  QRhiShaderResourceBinding::Data::Data(const
//      QRhiShaderResourceBinding::Data &other)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding::Data *ritual_ZN25QRhiShaderResourceBinding4DataC1ERKS0_(
    const QRhiShaderResourceBinding::Data *other) {
  return new QRhiShaderResourceBinding::Data(*other);
}

//  reads the data member int QRhiShaderResourceBinding::Data::binding
extern "C" Q_DECL_EXPORT
int ritual_get_25QRhiShaderResourceBinding4Data7binding(
    QRhiShaderResourceBinding::Data *self) {
  return self->binding;
}

//  writes the data member int QRhiShaderResourceBinding::Data::binding
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding4Data7binding(
    QRhiShaderResourceBinding::Data *self,
    int value) {
  self->binding = value;
}

//  reads the data member QRhiShaderResourceBinding::StageFlags
//      QRhiShaderResourceBinding::Data::stage
extern "C" Q_DECL_EXPORT
int ritual_get_25QRhiShaderResourceBinding4Data5stage(
    QRhiShaderResourceBinding::Data *self) {
  return static_cast<int>(self->stage.toInt());
}

//  writes the data member QRhiShaderResourceBinding::StageFlags
//      QRhiShaderResourceBinding::Data::stage
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding4Data5stage(
    QRhiShaderResourceBinding::Data *self,
    int value) {
  self->stage = QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(value);
}

//  reads the data member QRhiShaderResourceBinding::Type
//      QRhiShaderResourceBinding::Data::type
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding::Type ritual_get_25QRhiShaderResourceBinding4Data4type(
    QRhiShaderResourceBinding::Data *self) {
  return self->type;
}

//  writes the data member QRhiShaderResourceBinding::Type
//      QRhiShaderResourceBinding::Data::type
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding4Data4type(
    QRhiShaderResourceBinding::Data *self,
    QRhiShaderResourceBinding::Type value) {
  self->type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiShaderResourceBinding::Data, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiShaderResourceBinding_Data() {
  return new QMetaType(QMetaType::fromType<QRhiShaderResourceBinding::Data>());
}
