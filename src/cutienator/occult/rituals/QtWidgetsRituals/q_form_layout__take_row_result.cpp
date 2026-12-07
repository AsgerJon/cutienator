//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qformlayout.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(formlayout)
#if QT_CONFIG(formlayout)
#include <QtWidgets/qformlayout.h>

//  QFormLayout::TakeRowResult::~TakeRowResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFormLayout13TakeRowResultD1Ev(
    QFormLayout::TakeRowResult *self) {
  delete self;
}

#endif  // QT_CONFIG(formlayout)
#endif  // QT_CONFIG(formlayout)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(formlayout)
#if QT_CONFIG(formlayout)

//  QFormLayout::TakeRowResult::TakeRowResult()
extern "C" Q_DECL_EXPORT
QFormLayout::TakeRowResult *ritual_ZN11QFormLayout13TakeRowResultC1Ev() {
  return new QFormLayout::TakeRowResult();
}

//  QFormLayout::TakeRowResult::TakeRowResult(const
//      QFormLayout::TakeRowResult &other)
extern "C" Q_DECL_EXPORT
QFormLayout::TakeRowResult *ritual_ZN11QFormLayout13TakeRowResultC1ERKS0_(
    const QFormLayout::TakeRowResult *other) {
  return new QFormLayout::TakeRowResult(*other);
}

//  reads the data member QLayoutItem * QFormLayout::TakeRowResult::labelItem
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_get_11QFormLayout13TakeRowResult9labelItem(
    QFormLayout::TakeRowResult *self) {
  return self->labelItem;
}

//  writes the data member QLayoutItem *
//      QFormLayout::TakeRowResult::labelItem
extern "C" Q_DECL_EXPORT
void ritual_set_11QFormLayout13TakeRowResult9labelItem(
    QFormLayout::TakeRowResult *self,
    QLayoutItem *value) {
  self->labelItem = value;
}

//  reads the data member QLayoutItem * QFormLayout::TakeRowResult::fieldItem
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_get_11QFormLayout13TakeRowResult9fieldItem(
    QFormLayout::TakeRowResult *self) {
  return self->fieldItem;
}

//  writes the data member QLayoutItem *
//      QFormLayout::TakeRowResult::fieldItem
extern "C" Q_DECL_EXPORT
void ritual_set_11QFormLayout13TakeRowResult9fieldItem(
    QFormLayout::TakeRowResult *self,
    QLayoutItem *value) {
  self->fieldItem = value;
}

#endif  // QT_CONFIG(formlayout)
#endif  // QT_CONFIG(formlayout)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(formlayout)
#if QT_CONFIG(formlayout)

//  the QMetaType of QFormLayout::TakeRowResult, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFormLayout_TakeRowResult() {
  return new QMetaType(QMetaType::fromType<QFormLayout::TakeRowResult>());
}

#endif  // QT_CONFIG(formlayout)
#endif  // QT_CONFIG(formlayout)
