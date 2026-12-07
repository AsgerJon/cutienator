//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(itemviews)
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionViewItem::QStyleOptionViewItem()
extern "C" Q_DECL_EXPORT
QStyleOptionViewItem *ritual_ZN20QStyleOptionViewItemC1Ev() {
  return new QStyleOptionViewItem();
}

//  QStyleOptionViewItem::QStyleOptionViewItem(const QStyleOptionViewItem
//      &other)
extern "C" Q_DECL_EXPORT
QStyleOptionViewItem *ritual_ZN20QStyleOptionViewItemC1ERKS_(
    const QStyleOptionViewItem *other) {
  return new QStyleOptionViewItem(*other);
}

//  QStyleOptionViewItem &QStyleOptionViewItem::operator=(const
//      QStyleOptionViewItem &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionViewItem *ritual_ZN20QStyleOptionViewItemaSERKS_(
    QStyleOptionViewItem *self,
    const QStyleOptionViewItem *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionViewItem::QStyleOptionViewItem(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionViewItem *ritual_ZN20QStyleOptionViewItemC1Ei(int version) {
  return new QStyleOptionViewItem(version);
}

//  QStyleOptionViewItem::~QStyleOptionViewItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QStyleOptionViewItemD1Ev(QStyleOptionViewItem *self) {
  delete self;
}

#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemviews)
#include <QtCore/qsize.h>
#include <QtGui/qfont.h>
#include <QtCore/qlocale.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtGui/qicon.h>
#include <QtCore/qstring.h>
#include <QtGui/qbrush.h>

//  reads the data member Qt::Alignment
//      QStyleOptionViewItem::displayAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_20QStyleOptionViewItem16displayAlignment(
    QStyleOptionViewItem *self) {
  return static_cast<int>(self->displayAlignment.toInt());
}

//  writes the data member Qt::Alignment
//      QStyleOptionViewItem::displayAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem16displayAlignment(
    QStyleOptionViewItem *self,
    int value) {
  self->displayAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member Qt::Alignment
//      QStyleOptionViewItem::decorationAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_20QStyleOptionViewItem19decorationAlignment(
    QStyleOptionViewItem *self) {
  return static_cast<int>(self->decorationAlignment.toInt());
}

//  writes the data member Qt::Alignment
//      QStyleOptionViewItem::decorationAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem19decorationAlignment(
    QStyleOptionViewItem *self,
    int value) {
  self->decorationAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member Qt::TextElideMode
//      QStyleOptionViewItem::textElideMode
extern "C" Q_DECL_EXPORT
Qt::TextElideMode ritual_get_20QStyleOptionViewItem13textElideMode(
    QStyleOptionViewItem *self) {
  return self->textElideMode;
}

//  writes the data member Qt::TextElideMode
//      QStyleOptionViewItem::textElideMode
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem13textElideMode(
    QStyleOptionViewItem *self,
    Qt::TextElideMode value) {
  self->textElideMode = value;
}

//  reads the data member Position QStyleOptionViewItem::decorationPosition
extern "C" Q_DECL_EXPORT
QStyleOptionViewItem::Position ritual_get_20QStyleOptionViewItem18decorationPosition(
    QStyleOptionViewItem *self) {
  return self->decorationPosition;
}

//  writes the data member Position QStyleOptionViewItem::decorationPosition
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem18decorationPosition(
    QStyleOptionViewItem *self,
    QStyleOptionViewItem::Position value) {
  self->decorationPosition = value;
}

//  reads the data member QSize QStyleOptionViewItem::decorationSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_20QStyleOptionViewItem14decorationSize(
    QStyleOptionViewItem *self) {
  return &self->decorationSize;
}

//  writes the data member QSize QStyleOptionViewItem::decorationSize
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem14decorationSize(
    QStyleOptionViewItem *self,
    const QSize *value) {
  self->decorationSize = *value;
}

//  reads the data member QFont QStyleOptionViewItem::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_20QStyleOptionViewItem4font(QStyleOptionViewItem *self) {
  return &self->font;
}

//  writes the data member QFont QStyleOptionViewItem::font
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem4font(
    QStyleOptionViewItem *self,
    const QFont *value) {
  self->font = *value;
}

//  reads the data member bool QStyleOptionViewItem::showDecorationSelected
extern "C" Q_DECL_EXPORT
bool ritual_get_20QStyleOptionViewItem22showDecorationSelected(
    QStyleOptionViewItem *self) {
  return self->showDecorationSelected;
}

//  writes the data member bool QStyleOptionViewItem::showDecorationSelected
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem22showDecorationSelected(
    QStyleOptionViewItem *self,
    bool value) {
  self->showDecorationSelected = value;
}

//  reads the data member ViewItemFeatures QStyleOptionViewItem::features
extern "C" Q_DECL_EXPORT
int ritual_get_20QStyleOptionViewItem8features(QStyleOptionViewItem *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member ViewItemFeatures QStyleOptionViewItem::features
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem8features(
    QStyleOptionViewItem *self,
    int value) {
  self->features = QFlags<QStyleOptionViewItem::ViewItemFeature>::fromInt(value);
}

//  reads the data member QLocale QStyleOptionViewItem::locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_20QStyleOptionViewItem6locale(
    QStyleOptionViewItem *self) {
  return &self->locale;
}

//  writes the data member QLocale QStyleOptionViewItem::locale
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem6locale(
    QStyleOptionViewItem *self,
    const QLocale *value) {
  self->locale = *value;
}

//  reads the data member const QWidget * QStyleOptionViewItem::widget
extern "C" Q_DECL_EXPORT
const QWidget *ritual_get_20QStyleOptionViewItem6widget(
    QStyleOptionViewItem *self) {
  return self->widget;
}

//  writes the data member const QWidget * QStyleOptionViewItem::widget
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem6widget(
    QStyleOptionViewItem *self,
    const QWidget *value) {
  self->widget = value;
}

//  reads the data member QModelIndex QStyleOptionViewItem::index
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_get_20QStyleOptionViewItem5index(
    QStyleOptionViewItem *self) {
  return &self->index;
}

//  writes the data member QModelIndex QStyleOptionViewItem::index
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem5index(
    QStyleOptionViewItem *self,
    const QModelIndex *value) {
  self->index = *value;
}

//  reads the data member Qt::CheckState QStyleOptionViewItem::checkState
extern "C" Q_DECL_EXPORT
Qt::CheckState ritual_get_20QStyleOptionViewItem10checkState(
    QStyleOptionViewItem *self) {
  return self->checkState;
}

//  writes the data member Qt::CheckState QStyleOptionViewItem::checkState
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem10checkState(
    QStyleOptionViewItem *self,
    Qt::CheckState value) {
  self->checkState = value;
}

//  reads the data member QIcon QStyleOptionViewItem::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_20QStyleOptionViewItem4icon(QStyleOptionViewItem *self) {
  return &self->icon;
}

//  writes the data member QIcon QStyleOptionViewItem::icon
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem4icon(
    QStyleOptionViewItem *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member QString QStyleOptionViewItem::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QStyleOptionViewItem4text(QStyleOptionViewItem *self) {
  return new QString(self->text);
}

//  writes the data member QString QStyleOptionViewItem::text
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem4text(
    QStyleOptionViewItem *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member ViewItemPosition
//      QStyleOptionViewItem::viewItemPosition
extern "C" Q_DECL_EXPORT
QStyleOptionViewItem::ViewItemPosition ritual_get_20QStyleOptionViewItem16viewItemPosition(
    QStyleOptionViewItem *self) {
  return self->viewItemPosition;
}

//  writes the data member ViewItemPosition
//      QStyleOptionViewItem::viewItemPosition
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem16viewItemPosition(
    QStyleOptionViewItem *self,
    QStyleOptionViewItem::ViewItemPosition value) {
  self->viewItemPosition = value;
}

//  reads the data member QBrush QStyleOptionViewItem::backgroundBrush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_20QStyleOptionViewItem15backgroundBrush(
    QStyleOptionViewItem *self) {
  return &self->backgroundBrush;
}

//  writes the data member QBrush QStyleOptionViewItem::backgroundBrush
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionViewItem15backgroundBrush(
    QStyleOptionViewItem *self,
    const QBrush *value) {
  self->backgroundBrush = *value;
}

#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemviews)

//  the QMetaType of QStyleOptionViewItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionViewItem() {
  return new QMetaType(QMetaType::fromType<QStyleOptionViewItem>());
}

#endif  // QT_CONFIG(itemviews)
