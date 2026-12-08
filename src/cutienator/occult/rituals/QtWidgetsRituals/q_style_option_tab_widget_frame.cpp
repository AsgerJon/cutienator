//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(tabwidget)
#include <QtWidgets/qstyleoption.h>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtCore/qmetatype.h>

//  QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame()
extern "C" Q_DECL_EXPORT
QStyleOptionTabWidgetFrame *ritual_ZN26QStyleOptionTabWidgetFrameC1Ev() {
  return new QStyleOptionTabWidgetFrame();
}

//  QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(const
//      QStyleOptionTabWidgetFrame &other)
extern "C" Q_DECL_EXPORT
QStyleOptionTabWidgetFrame *ritual_ZN26QStyleOptionTabWidgetFrameC1ERKS_(
    const QStyleOptionTabWidgetFrame *other) {
  return new QStyleOptionTabWidgetFrame(*other);
}

//  QStyleOptionTabWidgetFrame &QStyleOptionTabWidgetFrame::operator=(const
//      QStyleOptionTabWidgetFrame &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionTabWidgetFrame *ritual_ZN26QStyleOptionTabWidgetFrameaSERKS_(
    QStyleOptionTabWidgetFrame *self,
    const QStyleOptionTabWidgetFrame *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionTabWidgetFrame *ritual_ZN26QStyleOptionTabWidgetFrameC1Ei(
    int version) {
  return new QStyleOptionTabWidgetFrame(version);
}

//  QStyleOptionTabWidgetFrame::~QStyleOptionTabWidgetFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QStyleOptionTabWidgetFrameD1Ev(
    QStyleOptionTabWidgetFrame *self) {
  delete self;
}

//  reads the data member int QStyleOptionTabWidgetFrame::lineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_26QStyleOptionTabWidgetFrame9lineWidth(
    QStyleOptionTabWidgetFrame *self) {
  return self->lineWidth;
}

//  writes the data member int QStyleOptionTabWidgetFrame::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_26QStyleOptionTabWidgetFrame9lineWidth(
    QStyleOptionTabWidgetFrame *self,
    int value) {
  self->lineWidth = value;
}

//  reads the data member int QStyleOptionTabWidgetFrame::midLineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_26QStyleOptionTabWidgetFrame12midLineWidth(
    QStyleOptionTabWidgetFrame *self) {
  return self->midLineWidth;
}

//  writes the data member int QStyleOptionTabWidgetFrame::midLineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_26QStyleOptionTabWidgetFrame12midLineWidth(
    QStyleOptionTabWidgetFrame *self,
    int value) {
  self->midLineWidth = value;
}

//  reads the data member QTabBar::Shape QStyleOptionTabWidgetFrame::shape
extern "C" Q_DECL_EXPORT
QTabBar::Shape ritual_get_26QStyleOptionTabWidgetFrame5shape(
    QStyleOptionTabWidgetFrame *self) {
  return self->shape;
}

//  writes the data member QTabBar::Shape QStyleOptionTabWidgetFrame::shape
extern "C" Q_DECL_EXPORT
void ritual_set_26QStyleOptionTabWidgetFrame5shape(
    QStyleOptionTabWidgetFrame *self,
    QTabBar::Shape value) {
  self->shape = value;
}

//  reads the data member QSize QStyleOptionTabWidgetFrame::tabBarSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_26QStyleOptionTabWidgetFrame10tabBarSize(
    QStyleOptionTabWidgetFrame *self) {
  return &self->tabBarSize;
}

//  writes the data member QSize QStyleOptionTabWidgetFrame::tabBarSize
extern "C" Q_DECL_EXPORT
void ritual_set_26QStyleOptionTabWidgetFrame10tabBarSize(
    QStyleOptionTabWidgetFrame *self,
    const QSize *value) {
  self->tabBarSize = *value;
}

//  reads the data member QSize
//      QStyleOptionTabWidgetFrame::rightCornerWidgetSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_26QStyleOptionTabWidgetFrame21rightCornerWidgetSize(
    QStyleOptionTabWidgetFrame *self) {
  return &self->rightCornerWidgetSize;
}

//  writes the data member QSize
//      QStyleOptionTabWidgetFrame::rightCornerWidgetSize
extern "C" Q_DECL_EXPORT
void ritual_set_26QStyleOptionTabWidgetFrame21rightCornerWidgetSize(
    QStyleOptionTabWidgetFrame *self,
    const QSize *value) {
  self->rightCornerWidgetSize = *value;
}

//  reads the data member QSize
//      QStyleOptionTabWidgetFrame::leftCornerWidgetSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_26QStyleOptionTabWidgetFrame20leftCornerWidgetSize(
    QStyleOptionTabWidgetFrame *self) {
  return &self->leftCornerWidgetSize;
}

//  writes the data member QSize
//      QStyleOptionTabWidgetFrame::leftCornerWidgetSize
extern "C" Q_DECL_EXPORT
void ritual_set_26QStyleOptionTabWidgetFrame20leftCornerWidgetSize(
    QStyleOptionTabWidgetFrame *self,
    const QSize *value) {
  self->leftCornerWidgetSize = *value;
}

//  reads the data member QRect QStyleOptionTabWidgetFrame::tabBarRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_26QStyleOptionTabWidgetFrame10tabBarRect(
    QStyleOptionTabWidgetFrame *self) {
  return &self->tabBarRect;
}

//  writes the data member QRect QStyleOptionTabWidgetFrame::tabBarRect
extern "C" Q_DECL_EXPORT
void ritual_set_26QStyleOptionTabWidgetFrame10tabBarRect(
    QStyleOptionTabWidgetFrame *self,
    const QRect *value) {
  self->tabBarRect = *value;
}

//  reads the data member QRect QStyleOptionTabWidgetFrame::selectedTabRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_26QStyleOptionTabWidgetFrame15selectedTabRect(
    QStyleOptionTabWidgetFrame *self) {
  return &self->selectedTabRect;
}

//  writes the data member QRect QStyleOptionTabWidgetFrame::selectedTabRect
extern "C" Q_DECL_EXPORT
void ritual_set_26QStyleOptionTabWidgetFrame15selectedTabRect(
    QStyleOptionTabWidgetFrame *self,
    const QRect *value) {
  self->selectedTabRect = *value;
}

//  the QMetaType of QStyleOptionTabWidgetFrame, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionTabWidgetFrame() {
  return new QMetaType(QMetaType::fromType<QStyleOptionTabWidgetFrame>());
}

#endif  // QT_CONFIG(tabwidget)
