//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(tabbar)
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionTab::QStyleOptionTab()
extern "C" Q_DECL_EXPORT
QStyleOptionTab *ritual_ZN15QStyleOptionTabC1Ev() {
  return new QStyleOptionTab();
}

//  QStyleOptionTab::QStyleOptionTab(const QStyleOptionTab &other)
extern "C" Q_DECL_EXPORT
QStyleOptionTab *ritual_ZN15QStyleOptionTabC1ERKS_(
    const QStyleOptionTab *other) {
  return new QStyleOptionTab(*other);
}

//  QStyleOptionTab &QStyleOptionTab::operator=(const QStyleOptionTab &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionTab *ritual_ZN15QStyleOptionTabaSERKS_(
    QStyleOptionTab *self,
    const QStyleOptionTab *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionTab::QStyleOptionTab(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionTab *ritual_ZN15QStyleOptionTabC1Ei(int version) {
  return new QStyleOptionTab(version);
}

//  QStyleOptionTab::~QStyleOptionTab()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStyleOptionTabD1Ev(QStyleOptionTab *self) {
  delete self;
}

#endif  // QT_CONFIG(tabbar)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(tabbar)
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtCore/qsize.h>

//  reads the data member QTabBar::Shape QStyleOptionTab::shape
extern "C" Q_DECL_EXPORT
QTabBar::Shape ritual_get_15QStyleOptionTab5shape(QStyleOptionTab *self) {
  return self->shape;
}

//  writes the data member QTabBar::Shape QStyleOptionTab::shape
extern "C" Q_DECL_EXPORT
void ritual_set_15QStyleOptionTab5shape(
    QStyleOptionTab *self,
    QTabBar::Shape value) {
  self->shape = value;
}

//  reads the data member QString QStyleOptionTab::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QStyleOptionTab4text(QStyleOptionTab *self) {
  return new QString(self->text);
}

//  writes the data member QString QStyleOptionTab::text
extern "C" Q_DECL_EXPORT
void ritual_set_15QStyleOptionTab4text(
    QStyleOptionTab *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QIcon QStyleOptionTab::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_15QStyleOptionTab4icon(QStyleOptionTab *self) {
  return &self->icon;
}

//  writes the data member QIcon QStyleOptionTab::icon
extern "C" Q_DECL_EXPORT
void ritual_set_15QStyleOptionTab4icon(
    QStyleOptionTab *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member int QStyleOptionTab::row
extern "C" Q_DECL_EXPORT
int ritual_get_15QStyleOptionTab3row(QStyleOptionTab *self) {
  return self->row;
}

//  writes the data member int QStyleOptionTab::row
extern "C" Q_DECL_EXPORT
void ritual_set_15QStyleOptionTab3row(QStyleOptionTab *self, int value) {
  self->row = value;
}

//  reads the data member TabPosition QStyleOptionTab::position
extern "C" Q_DECL_EXPORT
QStyleOptionTab::TabPosition ritual_get_15QStyleOptionTab8position(
    QStyleOptionTab *self) {
  return self->position;
}

//  writes the data member TabPosition QStyleOptionTab::position
extern "C" Q_DECL_EXPORT
void ritual_set_15QStyleOptionTab8position(
    QStyleOptionTab *self,
    QStyleOptionTab::TabPosition value) {
  self->position = value;
}

//  reads the data member SelectedPosition QStyleOptionTab::selectedPosition
extern "C" Q_DECL_EXPORT
QStyleOptionTab::SelectedPosition ritual_get_15QStyleOptionTab16selectedPosition(
    QStyleOptionTab *self) {
  return self->selectedPosition;
}

//  writes the data member SelectedPosition QStyleOptionTab::selectedPosition
extern "C" Q_DECL_EXPORT
void ritual_set_15QStyleOptionTab16selectedPosition(
    QStyleOptionTab *self,
    QStyleOptionTab::SelectedPosition value) {
  self->selectedPosition = value;
}

//  reads the data member CornerWidgets QStyleOptionTab::cornerWidgets
extern "C" Q_DECL_EXPORT
int ritual_get_15QStyleOptionTab13cornerWidgets(QStyleOptionTab *self) {
  return static_cast<int>(self->cornerWidgets.toInt());
}

//  writes the data member CornerWidgets QStyleOptionTab::cornerWidgets
extern "C" Q_DECL_EXPORT
void ritual_set_15QStyleOptionTab13cornerWidgets(
    QStyleOptionTab *self,
    int value) {
  self->cornerWidgets = QFlags<QStyleOptionTab::CornerWidget>::fromInt(value);
}

//  reads the data member QSize QStyleOptionTab::iconSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_15QStyleOptionTab8iconSize(QStyleOptionTab *self) {
  return &self->iconSize;
}

//  writes the data member QSize QStyleOptionTab::iconSize
extern "C" Q_DECL_EXPORT
void ritual_set_15QStyleOptionTab8iconSize(
    QStyleOptionTab *self,
    const QSize *value) {
  self->iconSize = *value;
}

//  reads the data member bool QStyleOptionTab::documentMode
extern "C" Q_DECL_EXPORT
bool ritual_get_15QStyleOptionTab12documentMode(QStyleOptionTab *self) {
  return self->documentMode;
}

//  writes the data member bool QStyleOptionTab::documentMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QStyleOptionTab12documentMode(
    QStyleOptionTab *self,
    bool value) {
  self->documentMode = value;
}

//  reads the data member QSize QStyleOptionTab::leftButtonSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_15QStyleOptionTab14leftButtonSize(QStyleOptionTab *self) {
  return &self->leftButtonSize;
}

//  writes the data member QSize QStyleOptionTab::leftButtonSize
extern "C" Q_DECL_EXPORT
void ritual_set_15QStyleOptionTab14leftButtonSize(
    QStyleOptionTab *self,
    const QSize *value) {
  self->leftButtonSize = *value;
}

//  reads the data member QSize QStyleOptionTab::rightButtonSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_15QStyleOptionTab15rightButtonSize(QStyleOptionTab *self) {
  return &self->rightButtonSize;
}

//  writes the data member QSize QStyleOptionTab::rightButtonSize
extern "C" Q_DECL_EXPORT
void ritual_set_15QStyleOptionTab15rightButtonSize(
    QStyleOptionTab *self,
    const QSize *value) {
  self->rightButtonSize = *value;
}

//  reads the data member TabFeatures QStyleOptionTab::features
extern "C" Q_DECL_EXPORT
int ritual_get_15QStyleOptionTab8features(QStyleOptionTab *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member TabFeatures QStyleOptionTab::features
extern "C" Q_DECL_EXPORT
void ritual_set_15QStyleOptionTab8features(
    QStyleOptionTab *self,
    int value) {
  self->features = QFlags<QStyleOptionTab::TabFeature>::fromInt(value);
}

//  reads the data member int QStyleOptionTab::tabIndex
extern "C" Q_DECL_EXPORT
int ritual_get_15QStyleOptionTab8tabIndex(QStyleOptionTab *self) {
  return self->tabIndex;
}

//  writes the data member int QStyleOptionTab::tabIndex
extern "C" Q_DECL_EXPORT
void ritual_set_15QStyleOptionTab8tabIndex(
    QStyleOptionTab *self,
    int value) {
  self->tabIndex = value;
}

#endif  // QT_CONFIG(tabbar)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(tabbar)

//  the QMetaType of QStyleOptionTab, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionTab() {
  return new QMetaType(QMetaType::fromType<QStyleOptionTab>());
}

#endif  // QT_CONFIG(tabbar)
