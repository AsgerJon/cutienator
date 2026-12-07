//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qversionnumber.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qversionnumber.h>
#include <QtCore/QVersionNumber>

//  QVersionNumber::It::It(const QVersionNumber *vn, qsizetype idx)
extern "C" Q_DECL_EXPORT
QVersionNumber::It *ritual_ZN14QVersionNumber2ItC1EPKS_x(
    const QVersionNumber *vn,
    qsizetype idx) {
  return new QVersionNumber::It(vn, idx);
}

//  bool operator==(It lhs, It rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN14QVersionNumber2ItES0_(
    const QVersionNumber::It *lhs,
    const QVersionNumber::It *rhs) {
  return operator==(*lhs, *rhs);
}

#if !(defined(__cpp_lib_three_way_comparison))
//  bool operator!=(It lhs, It rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN14QVersionNumber2ItES0_(
    const QVersionNumber::It *lhs,
    const QVersionNumber::It *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif  // !(defined(__cpp_lib_three_way_comparison))

#if !(defined(__cpp_lib_three_way_comparison))
//  bool operator<(It lhs, It rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltN14QVersionNumber2ItES0_(
    const QVersionNumber::It *lhs,
    const QVersionNumber::It *rhs) {
  return operator<(*lhs, *rhs);
}
#endif  // !(defined(__cpp_lib_three_way_comparison))

#if !(defined(__cpp_lib_three_way_comparison))
//  bool operator<=(It lhs, It rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleN14QVersionNumber2ItES0_(
    const QVersionNumber::It *lhs,
    const QVersionNumber::It *rhs) {
  return operator<=(*lhs, *rhs);
}
#endif  // !(defined(__cpp_lib_three_way_comparison))

#if !(defined(__cpp_lib_three_way_comparison))
//  bool operator>(It lhs, It rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtN14QVersionNumber2ItES0_(
    const QVersionNumber::It *lhs,
    const QVersionNumber::It *rhs) {
  return operator>(*lhs, *rhs);
}
#endif  // !(defined(__cpp_lib_three_way_comparison))

#if !(defined(__cpp_lib_three_way_comparison))
//  bool operator>=(It lhs, It rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeN14QVersionNumber2ItES0_(
    const QVersionNumber::It *lhs,
    const QVersionNumber::It *rhs) {
  return operator>=(*lhs, *rhs);
}
#endif  // !(defined(__cpp_lib_three_way_comparison))

//  QVersionNumber::It::It()
extern "C" Q_DECL_EXPORT
QVersionNumber::It *ritual_ZN14QVersionNumber2ItC1Ev() {
  return new QVersionNumber::It();
}

//  reference QVersionNumber::It::operator*() const
extern "C" Q_DECL_EXPORT
QVersionNumber::It::reference ritual_ZNK14QVersionNumber2ItdeEv(
    const QVersionNumber::It *self) {
  return self->operator*();
}

//  pointer QVersionNumber::It::operator->() const
extern "C" Q_DECL_EXPORT
QVersionNumber::It::pointer *ritual_ZNK14QVersionNumber2ItptEv(
    const QVersionNumber::It *self) {
  return new QVersionNumber::It::pointer(self->operator->());
}

//  It &QVersionNumber::It::operator++()
extern "C" Q_DECL_EXPORT
QVersionNumber::It *ritual_ZN14QVersionNumber2ItppEv(
    QVersionNumber::It *self) {
  return &(self->operator++());
}

//  It QVersionNumber::It::operator++(int a0)
extern "C" Q_DECL_EXPORT
QVersionNumber::It *ritual_ZN14QVersionNumber2ItppEi(
    QVersionNumber::It *self,
    int a0) {
  return new QVersionNumber::It(self->operator++(a0));
}

//  It &QVersionNumber::It::operator--()
extern "C" Q_DECL_EXPORT
QVersionNumber::It *ritual_ZN14QVersionNumber2ItmmEv(
    QVersionNumber::It *self) {
  return &(self->operator--());
}

//  It QVersionNumber::It::operator--(int a0)
extern "C" Q_DECL_EXPORT
QVersionNumber::It *ritual_ZN14QVersionNumber2ItmmEi(
    QVersionNumber::It *self,
    int a0) {
  return new QVersionNumber::It(self->operator--(a0));
}

//  It &QVersionNumber::It::operator+=(difference_type n)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QVersionNumber2ItpLEx(
    QVersionNumber::It *self,
    QVersionNumber::It::difference_type n) {
  self->operator+=(n);
}

//  It operator+(It it, difference_type n)
extern "C" Q_DECL_EXPORT
QVersionNumber::It *ritual_ZplN14QVersionNumber2ItEx(
    const QVersionNumber::It *it,
    QVersionNumber::It::difference_type n) {
  return new QVersionNumber::It(operator+(*it, n));
}

//  It operator+(difference_type n, It it)
extern "C" Q_DECL_EXPORT
QVersionNumber::It *ritual_ZplxN14QVersionNumber2ItE(
    QVersionNumber::It::difference_type n,
    const QVersionNumber::It *it) {
  return new QVersionNumber::It(operator+(n, *it));
}

//  It &QVersionNumber::It::operator-=(difference_type n)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QVersionNumber2ItmIEx(
    QVersionNumber::It *self,
    QVersionNumber::It::difference_type n) {
  self->operator-=(n);
}

//  It operator-(It it, difference_type n)
extern "C" Q_DECL_EXPORT
QVersionNumber::It *ritual_ZmiN14QVersionNumber2ItEx(
    const QVersionNumber::It *it,
    QVersionNumber::It::difference_type n) {
  return new QVersionNumber::It(operator-(*it, n));
}

//  difference_type operator-(It lhs, It rhs)
extern "C" Q_DECL_EXPORT
QVersionNumber::It::difference_type ritual_ZmiN14QVersionNumber2ItES0_(
    const QVersionNumber::It *lhs,
    const QVersionNumber::It *rhs) {
  return operator-(*lhs, *rhs);
}

//  reference QVersionNumber::It::operator[](difference_type n) const
extern "C" Q_DECL_EXPORT
QVersionNumber::It::reference ritual_ZNK14QVersionNumber2ItixEx(
    const QVersionNumber::It *self,
    QVersionNumber::It::difference_type n) {
  return self->operator[](n);
}

//  reads the data member const QVersionNumber * QVersionNumber::It::v
extern "C" Q_DECL_EXPORT
const QVersionNumber *ritual_get_14QVersionNumber2It1v(
    QVersionNumber::It *self) {
  return self->v;
}

//  writes the data member const QVersionNumber * QVersionNumber::It::v
extern "C" Q_DECL_EXPORT
void ritual_set_14QVersionNumber2It1v(
    QVersionNumber::It *self,
    const QVersionNumber *value) {
  self->v = value;
}

//  reads the data member qsizetype QVersionNumber::It::i
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_14QVersionNumber2It1i(QVersionNumber::It *self) {
  return self->i;
}

//  writes the data member qsizetype QVersionNumber::It::i
extern "C" Q_DECL_EXPORT
void ritual_set_14QVersionNumber2It1i(
    QVersionNumber::It *self,
    qsizetype value) {
  self->i = value;
}

//  a QVersionNumber::It::pointer a ritual of QVersionNumber::It gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVersionNumber_It__QVersionNumber_It_pointer(
    QVersionNumber::It::pointer *self) {
  delete self;
}

//  a QVersionNumber::It a ritual of QVersionNumber::It gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVersionNumber_It__QVersionNumber_It(
    QVersionNumber::It *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QVersionNumber::It::~It()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QVersionNumber2ItD1Ev(QVersionNumber::It *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVersionNumber::It, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVersionNumber_It() {
  return new QMetaType(QMetaType::fromType<QVersionNumber::It>());
}
