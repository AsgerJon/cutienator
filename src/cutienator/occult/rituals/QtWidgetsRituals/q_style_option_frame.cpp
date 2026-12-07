//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionFrame::QStyleOptionFrame()
extern "C" Q_DECL_EXPORT
QStyleOptionFrame *ritual_ZN17QStyleOptionFrameC1Ev() {
  return new QStyleOptionFrame();
}

//  QStyleOptionFrame::QStyleOptionFrame(const QStyleOptionFrame &other)
extern "C" Q_DECL_EXPORT
QStyleOptionFrame *ritual_ZN17QStyleOptionFrameC1ERKS_(
    const QStyleOptionFrame *other) {
  return new QStyleOptionFrame(*other);
}

//  QStyleOptionFrame &QStyleOptionFrame::operator=(const QStyleOptionFrame
//      &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionFrame *ritual_ZN17QStyleOptionFrameaSERKS_(
    QStyleOptionFrame *self,
    const QStyleOptionFrame *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionFrame::QStyleOptionFrame(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionFrame *ritual_ZN17QStyleOptionFrameC1Ei(int version) {
  return new QStyleOptionFrame(version);
}

//  QStyleOptionFrame::~QStyleOptionFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QStyleOptionFrameD1Ev(QStyleOptionFrame *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QStyleOptionFrame::lineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_17QStyleOptionFrame9lineWidth(QStyleOptionFrame *self) {
  return self->lineWidth;
}

//  writes the data member int QStyleOptionFrame::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_17QStyleOptionFrame9lineWidth(
    QStyleOptionFrame *self,
    int value) {
  self->lineWidth = value;
}

//  reads the data member int QStyleOptionFrame::midLineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_17QStyleOptionFrame12midLineWidth(QStyleOptionFrame *self) {
  return self->midLineWidth;
}

//  writes the data member int QStyleOptionFrame::midLineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_17QStyleOptionFrame12midLineWidth(
    QStyleOptionFrame *self,
    int value) {
  self->midLineWidth = value;
}

//  reads the data member FrameFeatures QStyleOptionFrame::features
extern "C" Q_DECL_EXPORT
int ritual_get_17QStyleOptionFrame8features(QStyleOptionFrame *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member FrameFeatures QStyleOptionFrame::features
extern "C" Q_DECL_EXPORT
void ritual_set_17QStyleOptionFrame8features(
    QStyleOptionFrame *self,
    int value) {
  self->features = QFlags<QStyleOptionFrame::FrameFeature>::fromInt(value);
}

//  reads the data member QFrame::Shape QStyleOptionFrame::frameShape
extern "C" Q_DECL_EXPORT
QFrame::Shape ritual_get_17QStyleOptionFrame10frameShape(
    QStyleOptionFrame *self) {
  return self->frameShape;
}

//  writes the data member QFrame::Shape QStyleOptionFrame::frameShape
extern "C" Q_DECL_EXPORT
void ritual_set_17QStyleOptionFrame10frameShape(
    QStyleOptionFrame *self,
    QFrame::Shape value) {
  self->frameShape = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleOptionFrame, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionFrame() {
  return new QMetaType(QMetaType::fromType<QStyleOptionFrame>());
}
