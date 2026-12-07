//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Edited by hand
//  on 2026-11-25: added by hand, instances of templates of the class: 2.
//  Kept as it is when the generator runs again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QV4::CompiledData::SaveableUnitPointer::SaveableUnitPointer(const Unit
//      *unit, quint32 temporaryFlags)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::SaveableUnitPointer *ritual_ZN3QV412CompiledData19SaveableUnitPointerC1EPKNS0_4UnitEj(
    const QV4::CompiledData::Unit *unit,
    quint32 temporaryFlags) {
  return new QV4::CompiledData::SaveableUnitPointer(unit, temporaryFlags);
}

//  QV4::CompiledData::SaveableUnitPointer::~SaveableUnitPointer()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData19SaveableUnitPointerD1Ev(
    QV4::CompiledData::SaveableUnitPointer *self) {
  delete self;
}

//  bool QV4::CompiledData::SaveableUnitPointer::writeDataToFile(const
//      QString &outputFileName, const char *data, quint32 size, QString
//      *errorString)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV412CompiledData19SaveableUnitPointer15writeDataToFileERK7QStringPKcjPS2_(
    const QString *outputFileName,
    const char *data,
    quint32 size,
    QString *errorString) {
  return QV4::CompiledData::SaveableUnitPointer::writeDataToFile(
      *outputFileName,
      data,
      size,
      errorString);
}

//  quint32_le &QV4::CompiledData::SaveableUnitPointer::mutableFlags() const
extern "C" Q_DECL_EXPORT
quint32_le *ritual_ZNK3QV412CompiledData19SaveableUnitPointer12mutableFlagsEv(
    const QV4::CompiledData::SaveableUnitPointer *self) {
  return &(self->mutableFlags());
}

//  quint32 QV4::CompiledData::SaveableUnitPointer::size() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK3QV412CompiledData19SaveableUnitPointer4sizeEv(
    const QV4::CompiledData::SaveableUnitPointer *self) {
  return self->size();
}

//  const char *QV4::CompiledData::SaveableUnitPointer::data<char>() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK3QV412CompiledData19SaveableUnitPointer4dataIcEEPKT_v(
    const QV4::CompiledData::SaveableUnitPointer *self) {
  return self->data<char>();
}

//  const unsigned char *QV4::CompiledData::SaveableUnitPointer::
//      data<unsigned char>() const
extern "C" Q_DECL_EXPORT
const unsigned char *ritual_ZNK3QV412CompiledData19SaveableUnitPointer4dataIhEEPKT_v(
    const QV4::CompiledData::SaveableUnitPointer *self) {
  return self->data<unsigned char>();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const Unit *
//      QV4::CompiledData::SaveableUnitPointer::unit
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Unit *ritual_get_3QV412CompiledData19SaveableUnitPointer4unit(
    QV4::CompiledData::SaveableUnitPointer *self) {
  return self->unit;
}

//  writes the data member const Unit *
//      QV4::CompiledData::SaveableUnitPointer::unit
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData19SaveableUnitPointer4unit(
    QV4::CompiledData::SaveableUnitPointer *self,
    const QV4::CompiledData::Unit *value) {
  self->unit = value;
}

//  reads the data member quint32
//      QV4::CompiledData::SaveableUnitPointer::temporaryFlags
extern "C" Q_DECL_EXPORT
quint32 ritual_get_3QV412CompiledData19SaveableUnitPointer14temporaryFlags(
    QV4::CompiledData::SaveableUnitPointer *self) {
  return self->temporaryFlags;
}

//  writes the data member quint32
//      QV4::CompiledData::SaveableUnitPointer::temporaryFlags
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData19SaveableUnitPointer14temporaryFlags(
    QV4::CompiledData::SaveableUnitPointer *self,
    quint32 value) {
  self->temporaryFlags = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::SaveableUnitPointer, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_SaveableUnitPointer() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::SaveableUnitPointer>());
}
