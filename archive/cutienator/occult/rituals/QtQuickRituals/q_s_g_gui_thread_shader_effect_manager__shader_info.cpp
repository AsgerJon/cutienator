//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgadaptationlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGGuiThreadShaderEffectManager::ShaderInfo::~ShaderInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QSGGuiThreadShaderEffectManager10ShaderInfoD1Ev(
    QSGGuiThreadShaderEffectManager::ShaderInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtGui/QtGui>
#include <QtGui/rhi/qshader.h>
#include <QtCore/qlist.h>

//  QSGGuiThreadShaderEffectManager::ShaderInfo::ShaderInfo()
extern "C" Q_DECL_EXPORT
QSGGuiThreadShaderEffectManager::ShaderInfo *ritual_ZN31QSGGuiThreadShaderEffectManager10ShaderInfoC1Ev() {
  return new QSGGuiThreadShaderEffectManager::ShaderInfo();
}

//  QSGGuiThreadShaderEffectManager::ShaderInfo::ShaderInfo(const
//      QSGGuiThreadShaderEffectManager::ShaderInfo &other)
extern "C" Q_DECL_EXPORT
QSGGuiThreadShaderEffectManager::ShaderInfo *ritual_ZN31QSGGuiThreadShaderEffectManager10ShaderInfoC1ERKS0_(
    const QSGGuiThreadShaderEffectManager::ShaderInfo *other) {
  return new QSGGuiThreadShaderEffectManager::ShaderInfo(*other);
}

//  reads the data member QString
//      QSGGuiThreadShaderEffectManager::ShaderInfo::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo4name(
    QSGGuiThreadShaderEffectManager::ShaderInfo *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      QSGGuiThreadShaderEffectManager::ShaderInfo::name
extern "C" Q_DECL_EXPORT
void ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo4name(
    QSGGuiThreadShaderEffectManager::ShaderInfo *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QShader
//      QSGGuiThreadShaderEffectManager::ShaderInfo::rhiShader
extern "C" Q_DECL_EXPORT
QShader *ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo9rhiShader(
    QSGGuiThreadShaderEffectManager::ShaderInfo *self) {
  return &self->rhiShader;
}

//  writes the data member QShader
//      QSGGuiThreadShaderEffectManager::ShaderInfo::rhiShader
extern "C" Q_DECL_EXPORT
void ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo9rhiShader(
    QSGGuiThreadShaderEffectManager::ShaderInfo *self,
    const QShader *value) {
  self->rhiShader = *value;
}

//  reads the data member Type
//      QSGGuiThreadShaderEffectManager::ShaderInfo::type
extern "C" Q_DECL_EXPORT
QSGGuiThreadShaderEffectManager::ShaderInfo::Type ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo4type(
    QSGGuiThreadShaderEffectManager::ShaderInfo *self) {
  return self->type;
}

//  writes the data member Type
//      QSGGuiThreadShaderEffectManager::ShaderInfo::type
extern "C" Q_DECL_EXPORT
void ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo4type(
    QSGGuiThreadShaderEffectManager::ShaderInfo *self,
    QSGGuiThreadShaderEffectManager::ShaderInfo::Type value) {
  self->type = value;
}

//  reads the data member QList<Variable>
//      QSGGuiThreadShaderEffectManager::ShaderInfo::variables
extern "C" Q_DECL_EXPORT
QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable> *ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo9variables(
    QSGGuiThreadShaderEffectManager::ShaderInfo *self) {
  return &self->variables;
}

//  writes the data member QList<Variable>
//      QSGGuiThreadShaderEffectManager::ShaderInfo::variables
extern "C" Q_DECL_EXPORT
void ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo9variables(
    QSGGuiThreadShaderEffectManager::ShaderInfo *self,
    const QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable> *value) {
  self->variables = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGGuiThreadShaderEffectManager::ShaderInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGGuiThreadShaderEffectManager_ShaderInfo() {
  return new QMetaType(QMetaType::fromType<QSGGuiThreadShaderEffectManager::ShaderInfo>());
}
