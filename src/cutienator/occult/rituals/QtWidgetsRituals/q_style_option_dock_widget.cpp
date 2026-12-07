//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionDockWidget::QStyleOptionDockWidget()
extern "C" Q_DECL_EXPORT
QStyleOptionDockWidget *ritual_ZN22QStyleOptionDockWidgetC1Ev() {
  return new QStyleOptionDockWidget();
}

//  QStyleOptionDockWidget::QStyleOptionDockWidget(const
//      QStyleOptionDockWidget &other)
extern "C" Q_DECL_EXPORT
QStyleOptionDockWidget *ritual_ZN22QStyleOptionDockWidgetC1ERKS_(
    const QStyleOptionDockWidget *other) {
  return new QStyleOptionDockWidget(*other);
}

//  QStyleOptionDockWidget &QStyleOptionDockWidget::operator=(const
//      QStyleOptionDockWidget &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionDockWidget *ritual_ZN22QStyleOptionDockWidgetaSERKS_(
    QStyleOptionDockWidget *self,
    const QStyleOptionDockWidget *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionDockWidget::QStyleOptionDockWidget(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionDockWidget *ritual_ZN22QStyleOptionDockWidgetC1Ei(int version) {
  return new QStyleOptionDockWidget(version);
}

//  QStyleOptionDockWidget::~QStyleOptionDockWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QStyleOptionDockWidgetD1Ev(QStyleOptionDockWidget *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member QString QStyleOptionDockWidget::title
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QStyleOptionDockWidget5title(
    QStyleOptionDockWidget *self) {
  return new QString(self->title);
}

//  writes the data member QString QStyleOptionDockWidget::title
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionDockWidget5title(
    QStyleOptionDockWidget *self,
    const QString *value) {
  self->title = *value;
}

//  reads the data member bool QStyleOptionDockWidget::closable
extern "C" Q_DECL_EXPORT
bool ritual_get_22QStyleOptionDockWidget8closable(
    QStyleOptionDockWidget *self) {
  return self->closable;
}

//  writes the data member bool QStyleOptionDockWidget::closable
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionDockWidget8closable(
    QStyleOptionDockWidget *self,
    bool value) {
  self->closable = value;
}

//  reads the data member bool QStyleOptionDockWidget::movable
extern "C" Q_DECL_EXPORT
bool ritual_get_22QStyleOptionDockWidget7movable(
    QStyleOptionDockWidget *self) {
  return self->movable;
}

//  writes the data member bool QStyleOptionDockWidget::movable
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionDockWidget7movable(
    QStyleOptionDockWidget *self,
    bool value) {
  self->movable = value;
}

//  reads the data member bool QStyleOptionDockWidget::floatable
extern "C" Q_DECL_EXPORT
bool ritual_get_22QStyleOptionDockWidget9floatable(
    QStyleOptionDockWidget *self) {
  return self->floatable;
}

//  writes the data member bool QStyleOptionDockWidget::floatable
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionDockWidget9floatable(
    QStyleOptionDockWidget *self,
    bool value) {
  self->floatable = value;
}

//  reads the data member bool QStyleOptionDockWidget::verticalTitleBar
extern "C" Q_DECL_EXPORT
bool ritual_get_22QStyleOptionDockWidget16verticalTitleBar(
    QStyleOptionDockWidget *self) {
  return self->verticalTitleBar;
}

//  writes the data member bool QStyleOptionDockWidget::verticalTitleBar
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionDockWidget16verticalTitleBar(
    QStyleOptionDockWidget *self,
    bool value) {
  self->verticalTitleBar = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleOptionDockWidget, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionDockWidget() {
  return new QMetaType(QMetaType::fromType<QStyleOptionDockWidget>());
}
