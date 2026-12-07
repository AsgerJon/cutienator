//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qabstractnativeeventfilter.h, Qt 6.12.0. Changes made here are
//  lost, save CuteQAbstractNativeEventFilter,
//  ritual_ZN26QAbstractNativeEventFilterC1Ev and
//  ritual_take_QAbstractNativeEventFilter, written by hand on 2026-12-07
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qabstractnativeeventfilter.h>
#include <QtCore/qbytearray.h>
#include <cstring>

//  A QAbstractNativeEventFilter that Python can take functions over in.
//  Every QAbstractNativeEventFilter Python makes is one. Its function
//  asks the Python function handed over for it; without one, it filters
//  nothing, as Qt has no function of its own there. Written by hand on
//  2026-12-07: C++ hands the event type by its address, the message as
//  its address, and the address of the result, or none, into which the
//  result Python gives back is written; see CuteMixin._turnHanded and
//  CuteMixin._writeReferences.
typedef bool (*CuteQAbstractNativeEventFilterCall0)(
    const void *, const QByteArray *, void *, qintptr *, int *);
class CuteQAbstractNativeEventFilter : public QAbstractNativeEventFilter {
public:
  using QAbstractNativeEventFilter::QAbstractNativeEventFilter;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(
            key,
            "_ZN26QAbstractNativeEventFilter17nativeEventFilterERK10"
            "QByteArrayPvPx")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  bool QAbstractNativeEventFilter::nativeEventFilter(const QByteArray
  //      &eventType, void *message, qintptr *result)
  bool nativeEventFilter(const QByteArray &eventType, void *message,
                         qintptr *result) override {
    if (taken[0]) {
      int handled = 0;
      CuteQAbstractNativeEventFilterCall0 call =
          reinterpret_cast<CuteQAbstractNativeEventFilterCall0>(taken[0]);
      bool given = call(this, &eventType, message, result, &handled);
      if (handled) return given;
    }
    return bool();
  }
};

//  QAbstractNativeEventFilter::QAbstractNativeEventFilter()
extern "C" Q_DECL_EXPORT
QAbstractNativeEventFilter *ritual_ZN26QAbstractNativeEventFilterC1Ev() {
  return new CuteQAbstractNativeEventFilter();
}

//  a Python function taken by a CuteQAbstractNativeEventFilter, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractNativeEventFilter(
    QAbstractNativeEventFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractNativeEventFilter *>(self)->take(
      key, call);
}

//  QAbstractNativeEventFilter::~QAbstractNativeEventFilter()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractNativeEventFilterD1Ev(
    QAbstractNativeEventFilter *self) {
  delete self;
}

//  bool QAbstractNativeEventFilter::nativeEventFilter(const QByteArray
//      &eventType, void *message, qintptr *result)
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QAbstractNativeEventFilter17nativeEventFilterERK10QByteArrayPvPx(
    QAbstractNativeEventFilter *self,
    const QByteArray *eventType,
    void *message,
    qintptr *result) {
  return self->nativeEventFilter(*eventType, message, result);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  reads the data member QAbstractNativeEventFilterPrivate *
//      QAbstractNativeEventFilter::d
extern "C" Q_DECL_EXPORT
QAbstractNativeEventFilterPrivate *ritual_get_26QAbstractNativeEventFilter1d(
    QAbstractNativeEventFilter *self) {
  return self->d;
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  writes the data member QAbstractNativeEventFilterPrivate *
//      QAbstractNativeEventFilter::d
extern "C" Q_DECL_EXPORT
void ritual_set_26QAbstractNativeEventFilter1d(
    QAbstractNativeEventFilter *self,
    QAbstractNativeEventFilterPrivate *value) {
  self->d = value;
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  QList<QAbstractNativeEventFilter *>::QList()
extern "C" Q_DECL_EXPORT
QList<QAbstractNativeEventFilter *> *ritual_list_make_QAbstractNativeEventFilter_ptr() {
  return new QList<QAbstractNativeEventFilter *>();
}

//  void QList<QAbstractNativeEventFilter *>::append(const
//      QAbstractNativeEventFilter * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QAbstractNativeEventFilter_ptr(
    QList<QAbstractNativeEventFilter *> *self,
    QAbstractNativeEventFilter *element) {
  self->append(element);
}

//  qsizetype QList<QAbstractNativeEventFilter *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QAbstractNativeEventFilter_ptr(
    const QList<QAbstractNativeEventFilter *> *self) {
  return self->size();
}

//  const QAbstractNativeEventFilter * &QList<QAbstractNativeEventFilter
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QAbstractNativeEventFilter *ritual_list_at_QAbstractNativeEventFilter_ptr(
    const QList<QAbstractNativeEventFilter *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QAbstractNativeEventFilter *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QAbstractNativeEventFilter_ptr(
    QList<QAbstractNativeEventFilter *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractNativeEventFilter, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractNativeEventFilter() {
  return new QMetaType(QMetaType::fromType<QAbstractNativeEventFilter>());
}

//  the QMetaType of QList<QAbstractNativeEventFilter *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QAbstractNativeEventFilter_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QAbstractNativeEventFilter *>>());
}

//  the QMetaSequence of QList<QAbstractNativeEventFilter *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QAbstractNativeEventFilter_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QAbstractNativeEventFilter *>>());
}
