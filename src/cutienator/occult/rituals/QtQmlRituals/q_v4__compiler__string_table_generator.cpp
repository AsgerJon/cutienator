//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compiler_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QV4::Compiler::StringTableGenerator::StringTableGenerator()
extern "C" Q_DECL_EXPORT
QV4::Compiler::StringTableGenerator *ritual_ZN3QV48Compiler20StringTableGeneratorC1Ev() {
  return new QV4::Compiler::StringTableGenerator();
}

//  int QV4::Compiler::StringTableGenerator::registerString(const QString
//      &str)
extern "C" Q_DECL_EXPORT
int ritual_ZN3QV48Compiler20StringTableGenerator14registerStringERK7QString(
    QV4::Compiler::StringTableGenerator *self,
    const QString *str) {
  return self->registerString(*str);
}

//  int QV4::Compiler::StringTableGenerator::getStringId(const QString
//      &string) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK3QV48Compiler20StringTableGenerator11getStringIdERK7QString(
    const QV4::Compiler::StringTableGenerator *self,
    const QString *string) {
  return self->getStringId(*string);
}

//  bool QV4::Compiler::StringTableGenerator::hasStringId(const QString
//      &string) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Compiler20StringTableGenerator11hasStringIdERK7QString(
    const QV4::Compiler::StringTableGenerator *self,
    const QString *string) {
  return self->hasStringId(*string);
}

//  QString QV4::Compiler::StringTableGenerator::stringForIndex(int index)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK3QV48Compiler20StringTableGenerator14stringForIndexEi(
    const QV4::Compiler::StringTableGenerator *self,
    int index) {
  return new QString(self->stringForIndex(index));
}

//  uint QV4::Compiler::StringTableGenerator::stringCount() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK3QV48Compiler20StringTableGenerator11stringCountEv(
    const QV4::Compiler::StringTableGenerator *self) {
  return self->stringCount();
}

//  uint QV4::Compiler::StringTableGenerator::sizeOfTableAndData() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK3QV48Compiler20StringTableGenerator18sizeOfTableAndDataEv(
    const QV4::Compiler::StringTableGenerator *self) {
  return self->sizeOfTableAndData();
}

//  void QV4::Compiler::StringTableGenerator::freeze()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler20StringTableGenerator6freezeEv(
    QV4::Compiler::StringTableGenerator *self) {
  self->freeze();
}

//  void QV4::Compiler::StringTableGenerator::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler20StringTableGenerator5clearEv(
    QV4::Compiler::StringTableGenerator *self) {
  self->clear();
}

//  void QV4::Compiler::StringTableGenerator::initializeFromBackingUnit(const
//      CompiledData::Unit *unit)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler20StringTableGenerator25initializeFromBackingUnitEPKNS_12CompiledData4UnitE(
    QV4::Compiler::StringTableGenerator *self,
    const QV4::CompiledData::Unit *unit) {
  self->initializeFromBackingUnit(unit);
}

//  void QV4::Compiler::StringTableGenerator::serialize(CompiledData::Unit
//      *unit)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler20StringTableGenerator9serializeEPNS_12CompiledData4UnitE(
    QV4::Compiler::StringTableGenerator *self,
    QV4::CompiledData::Unit *unit) {
  self->serialize(unit);
}

//  QStringList QV4::Compiler::StringTableGenerator::allStrings() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK3QV48Compiler20StringTableGenerator10allStringsEv(
    const QV4::Compiler::StringTableGenerator *self) {
  return new QList<QString>(self->allStrings());
}

//  QV4::Compiler::StringTableGenerator::~StringTableGenerator()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler20StringTableGeneratorD1Ev(
    QV4::Compiler::StringTableGenerator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Compiler::StringTableGenerator::StringTableGenerator(const
//      QV4::Compiler::StringTableGenerator &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::StringTableGenerator *ritual_ZN3QV48Compiler20StringTableGeneratorC1ERKS1_(
    const QV4::Compiler::StringTableGenerator *other) {
  return new QV4::Compiler::StringTableGenerator(*other);
}

//  reads the data member QStringList
//      QV4::Compiler::StringTableGenerator::strings
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_3QV48Compiler20StringTableGenerator7strings(
    QV4::Compiler::StringTableGenerator *self) {
  return &self->strings;
}

//  writes the data member QStringList
//      QV4::Compiler::StringTableGenerator::strings
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler20StringTableGenerator7strings(
    QV4::Compiler::StringTableGenerator *self,
    const QList<QString> *value) {
  self->strings = *value;
}

//  reads the data member uint
//      QV4::Compiler::StringTableGenerator::stringDataSize
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV48Compiler20StringTableGenerator14stringDataSize(
    QV4::Compiler::StringTableGenerator *self) {
  return self->stringDataSize;
}

//  writes the data member uint
//      QV4::Compiler::StringTableGenerator::stringDataSize
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler20StringTableGenerator14stringDataSize(
    QV4::Compiler::StringTableGenerator *self,
    uint value) {
  self->stringDataSize = value;
}

//  reads the data member uint
//      QV4::Compiler::StringTableGenerator::backingUnitTableSize
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV48Compiler20StringTableGenerator20backingUnitTableSize(
    QV4::Compiler::StringTableGenerator *self) {
  return self->backingUnitTableSize;
}

//  writes the data member uint
//      QV4::Compiler::StringTableGenerator::backingUnitTableSize
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler20StringTableGenerator20backingUnitTableSize(
    QV4::Compiler::StringTableGenerator *self,
    uint value) {
  self->backingUnitTableSize = value;
}

//  reads the data member bool QV4::Compiler::StringTableGenerator::frozen
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler20StringTableGenerator6frozen(
    QV4::Compiler::StringTableGenerator *self) {
  return self->frozen;
}

//  writes the data member bool QV4::Compiler::StringTableGenerator::frozen
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler20StringTableGenerator6frozen(
    QV4::Compiler::StringTableGenerator *self,
    bool value) {
  self->frozen = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::StringTableGenerator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_StringTableGenerator() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::StringTableGenerator>());
}
