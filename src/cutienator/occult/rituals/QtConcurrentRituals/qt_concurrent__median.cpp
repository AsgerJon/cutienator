//  Written by dev_tooling.RitualGenerator from the records of
//  QtConcurrent/qtconcurrentmedian.h, Qt 6.12.0. Changes made here are lost.
#include <QtConcurrent/qtconcurrent_global.h>
#if !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)
#include <QtConcurrent/qtconcurrentmedian.h>

//  QtConcurrent::Median::Median()
extern "C" Q_DECL_EXPORT
QtConcurrent::Median *ritual_ZN12QtConcurrent6MedianC1Ev() {
  return new QtConcurrent::Median();
}

//  void QtConcurrent::Median::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent6Median5resetEv(QtConcurrent::Median *self) {
  self->reset();
}

//  void QtConcurrent::Median::addValue(double value)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent6Median8addValueEd(
    QtConcurrent::Median *self,
    double value) {
  self->addValue(value);
}

//  bool QtConcurrent::Median::isMedianValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QtConcurrent6Median13isMedianValidEv(
    const QtConcurrent::Median *self) {
  return self->isMedianValid();
}

//  double QtConcurrent::Median::median()
extern "C" Q_DECL_EXPORT
double ritual_ZN12QtConcurrent6Median6medianEv(QtConcurrent::Median *self) {
  return self->median();
}

//  QtConcurrent::Median::~Median()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent6MedianD1Ev(QtConcurrent::Median *self) {
  delete self;
}

#endif  // !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)

//  QtConcurrent::Median::Median(const QtConcurrent::Median &other)
extern "C" Q_DECL_EXPORT
QtConcurrent::Median *ritual_ZN12QtConcurrent6MedianC1ERKS0_(
    const QtConcurrent::Median *other) {
  return new QtConcurrent::Median(*other);
}

//  reads the data member double QtConcurrent::Median::currentMedian
extern "C" Q_DECL_EXPORT
double ritual_get_12QtConcurrent6Median13currentMedian(
    QtConcurrent::Median *self) {
  return self->currentMedian;
}

//  writes the data member double QtConcurrent::Median::currentMedian
extern "C" Q_DECL_EXPORT
void ritual_set_12QtConcurrent6Median13currentMedian(
    QtConcurrent::Median *self,
    double value) {
  self->currentMedian = value;
}

//  reads the data member int QtConcurrent::Median::currentIndex
extern "C" Q_DECL_EXPORT
int ritual_get_12QtConcurrent6Median12currentIndex(
    QtConcurrent::Median *self) {
  return self->currentIndex;
}

//  writes the data member int QtConcurrent::Median::currentIndex
extern "C" Q_DECL_EXPORT
void ritual_set_12QtConcurrent6Median12currentIndex(
    QtConcurrent::Median *self,
    int value) {
  self->currentIndex = value;
}

//  reads the data member bool QtConcurrent::Median::valid
extern "C" Q_DECL_EXPORT
bool ritual_get_12QtConcurrent6Median5valid(QtConcurrent::Median *self) {
  return self->valid;
}

//  writes the data member bool QtConcurrent::Median::valid
extern "C" Q_DECL_EXPORT
void ritual_set_12QtConcurrent6Median5valid(
    QtConcurrent::Median *self,
    bool value) {
  self->valid = value;
}

//  reads the data member bool QtConcurrent::Median::dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_12QtConcurrent6Median5dirty(QtConcurrent::Median *self) {
  return self->dirty;
}

//  writes the data member bool QtConcurrent::Median::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_12QtConcurrent6Median5dirty(
    QtConcurrent::Median *self,
    bool value) {
  self->dirty = value;
}

#endif  // !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)

//  the QMetaType of QtConcurrent::Median, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtConcurrent_Median() {
  return new QMetaType(QMetaType::fromType<QtConcurrent::Median>());
}

#endif  // !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)
