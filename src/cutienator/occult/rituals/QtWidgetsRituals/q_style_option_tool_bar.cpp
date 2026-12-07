//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(toolbar)
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionToolBar::QStyleOptionToolBar()
extern "C" Q_DECL_EXPORT
QStyleOptionToolBar *ritual_ZN19QStyleOptionToolBarC1Ev() {
  return new QStyleOptionToolBar();
}

//  QStyleOptionToolBar::QStyleOptionToolBar(const QStyleOptionToolBar
//      &other)
extern "C" Q_DECL_EXPORT
QStyleOptionToolBar *ritual_ZN19QStyleOptionToolBarC1ERKS_(
    const QStyleOptionToolBar *other) {
  return new QStyleOptionToolBar(*other);
}

//  QStyleOptionToolBar &QStyleOptionToolBar::operator=(const
//      QStyleOptionToolBar &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionToolBar *ritual_ZN19QStyleOptionToolBaraSERKS_(
    QStyleOptionToolBar *self,
    const QStyleOptionToolBar *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionToolBar::QStyleOptionToolBar(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionToolBar *ritual_ZN19QStyleOptionToolBarC1Ei(int version) {
  return new QStyleOptionToolBar(version);
}

//  QStyleOptionToolBar::~QStyleOptionToolBar()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QStyleOptionToolBarD1Ev(QStyleOptionToolBar *self) {
  delete self;
}

#endif  // QT_CONFIG(toolbar)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(toolbar)

//  reads the data member ToolBarPosition QStyleOptionToolBar::positionOfLine
extern "C" Q_DECL_EXPORT
QStyleOptionToolBar::ToolBarPosition ritual_get_19QStyleOptionToolBar14positionOfLine(
    QStyleOptionToolBar *self) {
  return self->positionOfLine;
}

//  writes the data member ToolBarPosition
//      QStyleOptionToolBar::positionOfLine
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionToolBar14positionOfLine(
    QStyleOptionToolBar *self,
    QStyleOptionToolBar::ToolBarPosition value) {
  self->positionOfLine = value;
}

//  reads the data member ToolBarPosition
//      QStyleOptionToolBar::positionWithinLine
extern "C" Q_DECL_EXPORT
QStyleOptionToolBar::ToolBarPosition ritual_get_19QStyleOptionToolBar18positionWithinLine(
    QStyleOptionToolBar *self) {
  return self->positionWithinLine;
}

//  writes the data member ToolBarPosition
//      QStyleOptionToolBar::positionWithinLine
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionToolBar18positionWithinLine(
    QStyleOptionToolBar *self,
    QStyleOptionToolBar::ToolBarPosition value) {
  self->positionWithinLine = value;
}

//  reads the data member Qt::ToolBarArea QStyleOptionToolBar::toolBarArea
extern "C" Q_DECL_EXPORT
Qt::ToolBarArea ritual_get_19QStyleOptionToolBar11toolBarArea(
    QStyleOptionToolBar *self) {
  return self->toolBarArea;
}

//  writes the data member Qt::ToolBarArea QStyleOptionToolBar::toolBarArea
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionToolBar11toolBarArea(
    QStyleOptionToolBar *self,
    Qt::ToolBarArea value) {
  self->toolBarArea = value;
}

//  reads the data member ToolBarFeatures QStyleOptionToolBar::features
extern "C" Q_DECL_EXPORT
int ritual_get_19QStyleOptionToolBar8features(QStyleOptionToolBar *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member ToolBarFeatures QStyleOptionToolBar::features
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionToolBar8features(
    QStyleOptionToolBar *self,
    int value) {
  self->features = QFlags<QStyleOptionToolBar::ToolBarFeature>::fromInt(value);
}

//  reads the data member int QStyleOptionToolBar::lineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_19QStyleOptionToolBar9lineWidth(QStyleOptionToolBar *self) {
  return self->lineWidth;
}

//  writes the data member int QStyleOptionToolBar::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionToolBar9lineWidth(
    QStyleOptionToolBar *self,
    int value) {
  self->lineWidth = value;
}

//  reads the data member int QStyleOptionToolBar::midLineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_19QStyleOptionToolBar12midLineWidth(
    QStyleOptionToolBar *self) {
  return self->midLineWidth;
}

//  writes the data member int QStyleOptionToolBar::midLineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionToolBar12midLineWidth(
    QStyleOptionToolBar *self,
    int value) {
  self->midLineWidth = value;
}

#endif  // QT_CONFIG(toolbar)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(toolbar)

//  the QMetaType of QStyleOptionToolBar, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionToolBar() {
  return new QMetaType(QMetaType::fromType<QStyleOptionToolBar>());
}

#endif  // QT_CONFIG(toolbar)
