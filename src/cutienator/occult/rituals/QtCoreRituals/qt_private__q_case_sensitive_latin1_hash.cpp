//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qlatin1stringmatcher.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qlatin1stringmatcher.h>

//  QtPrivate::QCaseSensitiveLatin1Hash::QCaseSensitiveLatin1Hash()
extern "C" Q_DECL_EXPORT
QtPrivate::QCaseSensitiveLatin1Hash *ritual_ZN9QtPrivate24QCaseSensitiveLatin1HashC1Ev() {
  return new QtPrivate::QCaseSensitiveLatin1Hash();
}

//  std::size_t QtPrivate::QCaseSensitiveLatin1Hash::operator()(char c) const
extern "C" Q_DECL_EXPORT
std::size_t ritual_ZNK9QtPrivate24QCaseSensitiveLatin1HashclEc(
    const QtPrivate::QCaseSensitiveLatin1Hash *self,
    char c) {
  return self->operator()(c);
}

//  QtPrivate::QCaseSensitiveLatin1Hash::~QCaseSensitiveLatin1Hash()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate24QCaseSensitiveLatin1HashD1Ev(
    QtPrivate::QCaseSensitiveLatin1Hash *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::QCaseSensitiveLatin1Hash::QCaseSensitiveLatin1Hash(const
//      QtPrivate::QCaseSensitiveLatin1Hash &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QCaseSensitiveLatin1Hash *ritual_ZN9QtPrivate24QCaseSensitiveLatin1HashC1ERKS0_(
    const QtPrivate::QCaseSensitiveLatin1Hash *other) {
  return new QtPrivate::QCaseSensitiveLatin1Hash(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::QCaseSensitiveLatin1Hash, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QCaseSensitiveLatin1Hash() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QCaseSensitiveLatin1Hash>());
}
