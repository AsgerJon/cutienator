//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qlatin1stringmatcher.h, Qt 6.12.0. Edited by hand on 2026-11-25:
//  added by hand, rituals for functions the generator leaves out: 3. Kept as
//  it is when the generator runs again.
#include <QtCore/qlatin1stringmatcher.h>

//  QtPrivate::QCaseInsensitiveLatin1Hash::QCaseInsensitiveLatin1Hash()
extern "C" Q_DECL_EXPORT
QtPrivate::QCaseInsensitiveLatin1Hash *ritual_ZN9QtPrivate26QCaseInsensitiveLatin1HashC1Ev() {
  return new QtPrivate::QCaseInsensitiveLatin1Hash();
}

//  std::size_t QtPrivate::QCaseInsensitiveLatin1Hash::operator()(char c)
//      const
extern "C" Q_DECL_EXPORT
std::size_t ritual_ZNK9QtPrivate26QCaseInsensitiveLatin1HashclEc(
    const QtPrivate::QCaseInsensitiveLatin1Hash *self,
    char c) {
  return self->operator()(c);
}

//  int QtPrivate::QCaseInsensitiveLatin1Hash::difference(char lhs, char rhs)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QtPrivate26QCaseInsensitiveLatin1Hash10differenceEcc(
    char lhs,
    char rhs) {
  return QtPrivate::QCaseInsensitiveLatin1Hash::difference(lhs, rhs);
}

//  QtPrivate::QCaseInsensitiveLatin1Hash::~QCaseInsensitiveLatin1Hash()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate26QCaseInsensitiveLatin1HashD1Ev(
    QtPrivate::QCaseInsensitiveLatin1Hash *self) {
  delete self;
}

//  static auto QtPrivate::QCaseInsensitiveLatin1Hash::matcher(char ch)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9QtPrivate26QCaseInsensitiveLatin1Hash7matcherEc(
    char ch) {
  return new auto(QtPrivate::QCaseInsensitiveLatin1Hash::matcher(ch));
}

//  bool (lambda of
//      QtPrivate::QCaseInsensitiveLatin1Hash::matcher)::operator()(char
//      other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZZN9QtPrivate26QCaseInsensitiveLatin1Hash7matcherEcENKUlcE_clEc(
    const void *self,
    char other) {
  using Matcher = decltype(QtPrivate::QCaseInsensitiveLatin1Hash::matcher('\0'));
  return (*static_cast<const Matcher *>(self))(other);
}

//  a lambda QtPrivate::QCaseInsensitiveLatin1Hash::matcher gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtPrivate_QCaseInsensitiveLatin1Hash__matcher(
    void *self) {
  using Matcher = decltype(QtPrivate::QCaseInsensitiveLatin1Hash::matcher('\0'));
  delete static_cast<Matcher *>(self);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::QCaseInsensitiveLatin1Hash::QCaseInsensitiveLatin1Hash(const
//      QtPrivate::QCaseInsensitiveLatin1Hash &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QCaseInsensitiveLatin1Hash *ritual_ZN9QtPrivate26QCaseInsensitiveLatin1HashC1ERKS0_(
    const QtPrivate::QCaseInsensitiveLatin1Hash *other) {
  return new QtPrivate::QCaseInsensitiveLatin1Hash(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::QCaseInsensitiveLatin1Hash, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QCaseInsensitiveLatin1Hash() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QCaseInsensitiveLatin1Hash>());
}
