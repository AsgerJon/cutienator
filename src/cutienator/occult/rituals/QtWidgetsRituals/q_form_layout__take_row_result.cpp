//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qformlayout.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(formlayout)
#if QT_CONFIG(formlayout)
#include <QtWidgets/qformlayout.h>
#include <QtCore/qmetatype.h>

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

//  QFormLayout::TakeRowResult::~TakeRowResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFormLayout13TakeRowResultD1Ev(
    QFormLayout::TakeRowResult *self) {
  delete self;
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

//  the QMetaType of QFormLayout::TakeRowResult, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFormLayout_TakeRowResult() {
  return new QMetaType(QMetaType::fromType<QFormLayout::TakeRowResult>());
}

#endif  // QT_CONFIG(formlayout)
#endif  // QT_CONFIG(formlayout)
