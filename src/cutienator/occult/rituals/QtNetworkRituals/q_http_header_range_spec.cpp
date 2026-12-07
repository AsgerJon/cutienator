//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qhttpheaders.h, Qt 6.12.0. Changes made here are lost.
#include <QtNetwork/qhttpheaders.h>
#include <QtCore/qdebug.h>

//  bool QHttpHeaderRangeSpec::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QHttpHeaderRangeSpec7isValidEv(
    const QHttpHeaderRangeSpec *self) {
  return self->isValid();
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug debug, const QHttpHeaderRangeSpec &range)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK20QHttpHeaderRangeSpec(
    const QDebug *debug,
    const QHttpHeaderRangeSpec *range) {
  return new QDebug(operator<<(*debug, *range));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  bool operator==(const QHttpHeaderRangeSpec &lhs, const
//      QHttpHeaderRangeSpec &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK20QHttpHeaderRangeSpecS1_(
    const QHttpHeaderRangeSpec *lhs,
    const QHttpHeaderRangeSpec *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QHttpHeaderRangeSpec &lhs, const
//      QHttpHeaderRangeSpec &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK20QHttpHeaderRangeSpecS1_(
    const QHttpHeaderRangeSpec *lhs,
    const QHttpHeaderRangeSpec *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QHttpHeaderRangeSpec::~QHttpHeaderRangeSpec()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHttpHeaderRangeSpecD1Ev(QHttpHeaderRangeSpec *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QHttpHeaderRangeSpec::QHttpHeaderRangeSpec()
extern "C" Q_DECL_EXPORT
QHttpHeaderRangeSpec *ritual_ZN20QHttpHeaderRangeSpecC1Ev() {
  return new QHttpHeaderRangeSpec();
}

//  QHttpHeaderRangeSpec::QHttpHeaderRangeSpec(const QHttpHeaderRangeSpec
//      &other)
extern "C" Q_DECL_EXPORT
QHttpHeaderRangeSpec *ritual_ZN20QHttpHeaderRangeSpecC1ERKS_(
    const QHttpHeaderRangeSpec *other) {
  return new QHttpHeaderRangeSpec(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member std::optional<qint64> QHttpHeaderRangeSpec::start
extern "C" Q_DECL_EXPORT
long long *ritual_get_20QHttpHeaderRangeSpec5start(
    QHttpHeaderRangeSpec *self) {
  static thread_local long long held;
  return [](const std::optional<qint64> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->start);
}

//  writes the data member std::optional<qint64> QHttpHeaderRangeSpec::start
extern "C" Q_DECL_EXPORT
void ritual_set_20QHttpHeaderRangeSpec5start(
    QHttpHeaderRangeSpec *self,
    const long long *value) {
  self->start = value ? std::optional<qint64>(static_cast<qint64>(*value)) : std::optional<qint64>();
}

//  reads the data member std::optional<qint64> QHttpHeaderRangeSpec::end
extern "C" Q_DECL_EXPORT
long long *ritual_get_20QHttpHeaderRangeSpec3end(
    QHttpHeaderRangeSpec *self) {
  static thread_local long long held;
  return [](const std::optional<qint64> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->end);
}

//  writes the data member std::optional<qint64> QHttpHeaderRangeSpec::end
extern "C" Q_DECL_EXPORT
void ritual_set_20QHttpHeaderRangeSpec3end(
    QHttpHeaderRangeSpec *self,
    const long long *value) {
  self->end = value ? std::optional<qint64>(static_cast<qint64>(*value)) : std::optional<qint64>();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHttpHeaderRangeSpec, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpHeaderRangeSpec() {
  return new QMetaType(QMetaType::fromType<QHttpHeaderRangeSpec>());
}
