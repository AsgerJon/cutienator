//  Written by dev_tooling.RitualGenerator from the records of
//  QtUiTools/6.12.0/QtUiTools/private/quiloader_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtUiTools/QtUiTools>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtUiTools/6.12.0/QtUiTools/private/quiloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QUiItemRolePair::~QUiItemRolePair()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QUiItemRolePairD1Ev(QUiItemRolePair *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QUiItemRolePair::QUiItemRolePair()
extern "C" Q_DECL_EXPORT
QUiItemRolePair *ritual_ZN15QUiItemRolePairC1Ev() {
  return new QUiItemRolePair();
}

//  QUiItemRolePair::QUiItemRolePair(const QUiItemRolePair &other)
extern "C" Q_DECL_EXPORT
QUiItemRolePair *ritual_ZN15QUiItemRolePairC1ERKS_(
    const QUiItemRolePair *other) {
  return new QUiItemRolePair(*other);
}

//  reads the data member int QUiItemRolePair::realRole
extern "C" Q_DECL_EXPORT
int ritual_get_15QUiItemRolePair8realRole(QUiItemRolePair *self) {
  return self->realRole;
}

//  writes the data member int QUiItemRolePair::realRole
extern "C" Q_DECL_EXPORT
void ritual_set_15QUiItemRolePair8realRole(
    QUiItemRolePair *self,
    int value) {
  self->realRole = value;
}

//  reads the data member int QUiItemRolePair::shadowRole
extern "C" Q_DECL_EXPORT
int ritual_get_15QUiItemRolePair10shadowRole(QUiItemRolePair *self) {
  return self->shadowRole;
}

//  writes the data member int QUiItemRolePair::shadowRole
extern "C" Q_DECL_EXPORT
void ritual_set_15QUiItemRolePair10shadowRole(
    QUiItemRolePair *self,
    int value) {
  self->shadowRole = value;
}
