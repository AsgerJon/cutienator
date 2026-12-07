//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/qcanvasgradient.h, Qt 6.12.0. Changes made here are lost.
#include <QtCanvasPainter/qcanvasgradient.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>

//  bool operator==(const QCanvasGradientStop &lhs, const QCanvasGradientStop
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK19QCanvasGradientStopS1_(
    const QCanvasGradientStop *lhs,
    const QCanvasGradientStop *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QCanvasGradientStop &lhs, const QCanvasGradientStop
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK19QCanvasGradientStopS1_(
    const QCanvasGradientStop *lhs,
    const QCanvasGradientStop *rhs) {
  return operator!=(*lhs, *rhs);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug dbg, const QCanvasGradientStop &stop)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK19QCanvasGradientStop(
    const QDebug *dbg,
    const QCanvasGradientStop *stop) {
  return new QDebug(operator<<(*dbg, *stop));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator<<(QDataStream &a0, const QCanvasGradientStop &a1)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK19QCanvasGradientStop(
    QDataStream *a0,
    const QCanvasGradientStop *a1) {
  return &(operator<<(*a0, *a1));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator>>(QDataStream &a0, QCanvasGradientStop &a1)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR19QCanvasGradientStop(
    QDataStream *a0,
    QCanvasGradientStop *a1) {
  return &(operator>>(*a0, *a1));
}
#endif  // !defined(QT_NO_DATASTREAM)

//  QCanvasGradientStop::~QCanvasGradientStop()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCanvasGradientStopD1Ev(QCanvasGradientStop *self) {
  delete self;
}

//  QList<QCanvasGradientStop>::QList()
extern "C" Q_DECL_EXPORT
QList<QCanvasGradientStop> *ritual_list_make_QCanvasGradientStop() {
  return new QList<QCanvasGradientStop>();
}

//  void QList<QCanvasGradientStop>::append(const QCanvasGradientStop &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCanvasGradientStop(
    QList<QCanvasGradientStop> *self,
    const QCanvasGradientStop *element) {
  self->append(*element);
}

//  qsizetype QList<QCanvasGradientStop>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCanvasGradientStop(
    const QList<QCanvasGradientStop> *self) {
  return self->size();
}

//  const QCanvasGradientStop &QList<QCanvasGradientStop>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QCanvasGradientStop *ritual_list_at_QCanvasGradientStop(
    const QList<QCanvasGradientStop> *self,
    long long index) {
  return new QCanvasGradientStop(self->at(index));
}

//  QList<QCanvasGradientStop>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCanvasGradientStop(QList<QCanvasGradientStop> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>

//  QCanvasGradientStop::QCanvasGradientStop()
extern "C" Q_DECL_EXPORT
QCanvasGradientStop *ritual_ZN19QCanvasGradientStopC1Ev() {
  return new QCanvasGradientStop();
}

//  QCanvasGradientStop::QCanvasGradientStop(const QCanvasGradientStop
//      &other)
extern "C" Q_DECL_EXPORT
QCanvasGradientStop *ritual_ZN19QCanvasGradientStopC1ERKS_(
    const QCanvasGradientStop *other) {
  return new QCanvasGradientStop(*other);
}

//  reads the data member qreal QCanvasGradientStop::position
extern "C" Q_DECL_EXPORT
qreal ritual_get_19QCanvasGradientStop8position(QCanvasGradientStop *self) {
  return self->position;
}

//  writes the data member qreal QCanvasGradientStop::position
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasGradientStop8position(
    QCanvasGradientStop *self,
    qreal value) {
  self->position = value;
}

//  reads the data member QColor QCanvasGradientStop::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QCanvasGradientStop5color(QCanvasGradientStop *self) {
  return &self->color;
}

//  writes the data member QColor QCanvasGradientStop::color
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasGradientStop5color(
    QCanvasGradientStop *self,
    const QColor *value) {
  self->color = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanvasGradientStop, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasGradientStop() {
  return new QMetaType(QMetaType::fromType<QCanvasGradientStop>());
}

//  the QMetaType of QList<QCanvasGradientStop>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCanvasGradientStop() {
  return new QMetaType(QMetaType::fromType<QList<QCanvasGradientStop>>());
}

//  the QMetaSequence of QList<QCanvasGradientStop>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCanvasGradientStop() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCanvasGradientStop>>());
}
