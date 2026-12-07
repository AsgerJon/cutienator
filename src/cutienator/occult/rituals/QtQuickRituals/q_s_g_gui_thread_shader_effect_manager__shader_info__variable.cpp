//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgadaptationlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::~Variable()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QSGGuiThreadShaderEffectManager10ShaderInfo8VariableD1Ev(
    QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::Variable()
extern "C" Q_DECL_EXPORT
QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *ritual_ZN31QSGGuiThreadShaderEffectManager10ShaderInfo8VariableC1Ev() {
  return new QSGGuiThreadShaderEffectManager::ShaderInfo::Variable();
}

//  QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::Variable(const
//      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable &other)
extern "C" Q_DECL_EXPORT
QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *ritual_ZN31QSGGuiThreadShaderEffectManager10ShaderInfo8VariableC1ERKS1_(
    const QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *other) {
  return new QSGGuiThreadShaderEffectManager::ShaderInfo::Variable(*other);
}

//  reads the data member VariableType
//      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::type
extern "C" Q_DECL_EXPORT
QSGGuiThreadShaderEffectManager::ShaderInfo::VariableType ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo8Variable4type(
    QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *self) {
  return self->type;
}

//  writes the data member VariableType
//      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::type
extern "C" Q_DECL_EXPORT
void ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo8Variable4type(
    QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *self,
    QSGGuiThreadShaderEffectManager::ShaderInfo::VariableType value) {
  self->type = value;
}

//  reads the data member QByteArray
//      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo8Variable4name(
    QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *self) {
  return &self->name;
}

//  writes the data member QByteArray
//      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::name
extern "C" Q_DECL_EXPORT
void ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo8Variable4name(
    QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member uint
//      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::offset
extern "C" Q_DECL_EXPORT
uint ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo8Variable6offset(
    QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *self) {
  return self->offset;
}

//  writes the data member uint
//      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::offset
extern "C" Q_DECL_EXPORT
void ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo8Variable6offset(
    QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *self,
    uint value) {
  self->offset = value;
}

//  reads the data member uint
//      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::size
extern "C" Q_DECL_EXPORT
uint ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo8Variable4size(
    QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *self) {
  return self->size;
}

//  writes the data member uint
//      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::size
extern "C" Q_DECL_EXPORT
void ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo8Variable4size(
    QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *self,
    uint value) {
  self->size = value;
}

//  reads the data member int
//      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::bindPoint
extern "C" Q_DECL_EXPORT
int ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo8Variable9bindPoint(
    QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *self) {
  return self->bindPoint;
}

//  writes the data member int
//      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::bindPoint
extern "C" Q_DECL_EXPORT
void ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo8Variable9bindPoint(
    QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *self,
    int value) {
  self->bindPoint = value;
}

//  QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable>::QList()
extern "C" Q_DECL_EXPORT
QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable> *ritual_list_make_QSGGuiThreadShaderEffectManager__ShaderInfo__Variable() {
  return new QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable>();
}

//  void QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable>::append
//      (const QSGGuiThreadShaderEffectManager::ShaderInfo::Variable &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSGGuiThreadShaderEffectManager__ShaderInfo__Variable(
    QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable> *self,
    const QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *element) {
  self->append(*element);
}

//  qsizetype
//      QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSGGuiThreadShaderEffectManager__ShaderInfo__Variable(
    const QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable> *self) {
  return self->size();
}

//  const QSGGuiThreadShaderEffectManager::ShaderInfo::Variable &QList<QSGGui
//      ThreadShaderEffectManager::ShaderInfo::Variable>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSGGuiThreadShaderEffectManager::ShaderInfo::Variable *ritual_list_at_QSGGuiThreadShaderEffectManager__ShaderInfo__Variable(
    const QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable> *self,
    long long index) {
  return new QSGGuiThreadShaderEffectManager::ShaderInfo::Variable(self->at(index));
}

//  QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSGGuiThreadShaderEffectManager__ShaderInfo__Variable(
    QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGGuiThreadShaderEffectManager::ShaderInfo::Variable,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGGuiThreadShaderEffectManager_ShaderInfo_Variable() {
  return new QMetaType(QMetaType::fromType<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable>());
}

//  the QMetaType of
//      QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSGGuiThreadShaderEffectManager__ShaderInfo__Variable() {
  return new QMetaType(QMetaType::fromType<QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable>>());
}

//  the QMetaSequence of
//      QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSGGuiThreadShaderEffectManager__ShaderInfo__Variable() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable>>());
}
