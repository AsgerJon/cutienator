//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qstringbuilder.h, Qt 6.12.0. Edited by hand on 2026-11-25: added
//  by hand, rituals for functions the generator leaves out: 2. Kept as it is
//  when the generator runs again.
#include <QtCore/qstringbuilder.h>
#include <QtCore/qlatin1stringview.h>

//  void QAbstractConcatenable::appendLatin1To(QLatin1StringView in, QChar
//      *out)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractConcatenable14appendLatin1ToE13QLatin1StringP5QChar(
    const QLatin1String *in,
    QChar *out) {
  QAbstractConcatenable::appendLatin1To(*in, out);
}

//  QAbstractConcatenable::~QAbstractConcatenable()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractConcatenableD1Ev(QAbstractConcatenable *self) {
  delete self;
}

//  static void QAbstractConcatenable::convertFromUtf8(QByteArrayView in,
//      QChar *&out)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractConcatenable15convertFromUtf8E14QByteArrayViewRP5QChar(
    const QByteArrayView *in,
    QChar **out) {
  QAbstractConcatenable::convertFromUtf8(*in, *out);
}

//  static void QAbstractConcatenable::convertFromAscii(char a, QChar *&out)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractConcatenable16convertFromAsciiEcRP5QChar(
    char a,
    QChar **out) {
  QAbstractConcatenable::convertFromAscii(a, *out);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractConcatenable::QAbstractConcatenable()
extern "C" Q_DECL_EXPORT
QAbstractConcatenable *ritual_ZN21QAbstractConcatenableC1Ev() {
  return new QAbstractConcatenable();
}

//  QAbstractConcatenable::QAbstractConcatenable(const QAbstractConcatenable
//      &other)
extern "C" Q_DECL_EXPORT
QAbstractConcatenable *ritual_ZN21QAbstractConcatenableC1ERKS_(
    const QAbstractConcatenable *other) {
  return new QAbstractConcatenable(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractConcatenable, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractConcatenable() {
  return new QMetaType(QMetaType::fromType<QAbstractConcatenable>());
}
