//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgshadermaterialadapter_
//  p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgshadermaterialadapter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGCustomMaterialVariableSubstitution::~QSSGCustomMaterialVariableSubsti
//      tution()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QSSGCustomMaterialVariableSubstitutionD1Ev(
    QSSGCustomMaterialVariableSubstitution *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearrayview.h>

//  QSSGCustomMaterialVariableSubstitution::QSSGCustomMaterialVariableSubstit
//      ution()
extern "C" Q_DECL_EXPORT
QSSGCustomMaterialVariableSubstitution *ritual_ZN38QSSGCustomMaterialVariableSubstitutionC1Ev() {
  return new QSSGCustomMaterialVariableSubstitution();
}

//  QSSGCustomMaterialVariableSubstitution::QSSGCustomMaterialVariableSubstit
//      ution(const QSSGCustomMaterialVariableSubstitution &other)
extern "C" Q_DECL_EXPORT
QSSGCustomMaterialVariableSubstitution *ritual_ZN38QSSGCustomMaterialVariableSubstitutionC1ERKS_(
    const QSSGCustomMaterialVariableSubstitution *other) {
  return new QSSGCustomMaterialVariableSubstitution(*other);
}

//  reads the data member QByteArrayView
//      QSSGCustomMaterialVariableSubstitution::builtin
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_get_38QSSGCustomMaterialVariableSubstitution7builtin(
    QSSGCustomMaterialVariableSubstitution *self) {
  return &self->builtin;
}

//  writes the data member QByteArrayView
//      QSSGCustomMaterialVariableSubstitution::builtin
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGCustomMaterialVariableSubstitution7builtin(
    QSSGCustomMaterialVariableSubstitution *self,
    const QByteArrayView *value) {
  self->builtin = *value;
}

//  reads the data member QByteArrayView
//      QSSGCustomMaterialVariableSubstitution::actualName
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_get_38QSSGCustomMaterialVariableSubstitution10actualName(
    QSSGCustomMaterialVariableSubstitution *self) {
  return &self->actualName;
}

//  writes the data member QByteArrayView
//      QSSGCustomMaterialVariableSubstitution::actualName
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGCustomMaterialVariableSubstitution10actualName(
    QSSGCustomMaterialVariableSubstitution *self,
    const QByteArrayView *value) {
  self->actualName = *value;
}

//  reads the data member bool
//      QSSGCustomMaterialVariableSubstitution::multiViewDependent
extern "C" Q_DECL_EXPORT
bool ritual_get_38QSSGCustomMaterialVariableSubstitution18multiViewDependent(
    QSSGCustomMaterialVariableSubstitution *self) {
  return self->multiViewDependent;
}

//  writes the data member bool
//      QSSGCustomMaterialVariableSubstitution::multiViewDependent
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGCustomMaterialVariableSubstitution18multiViewDependent(
    QSSGCustomMaterialVariableSubstitution *self,
    bool value) {
  self->multiViewDependent = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGCustomMaterialVariableSubstitution, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGCustomMaterialVariableSubstitution() {
  return new QMetaType(QMetaType::fromType<QSSGCustomMaterialVariableSubstitution>());
}
