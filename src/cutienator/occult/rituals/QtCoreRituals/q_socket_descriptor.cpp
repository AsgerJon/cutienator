//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsocketnotifier.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qsocketnotifier.h>

//  QSocketDescriptor::QSocketDescriptor(DescriptorType descriptor)
extern "C" Q_DECL_EXPORT
QSocketDescriptor *ritual_ZN17QSocketDescriptorC1Ei(
    QSocketDescriptor::DescriptorType descriptor) {
  return new QSocketDescriptor(descriptor);
}

//  DescriptorType QSocketDescriptor::operator int() const
extern "C" Q_DECL_EXPORT
QSocketDescriptor::DescriptorType ritual_ZNK17QSocketDescriptorcviEv(
    const QSocketDescriptor *self) {
  return self->operator QSocketDescriptor::DescriptorType();
}

//  bool QSocketDescriptor::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QSocketDescriptor7isValidEv(const QSocketDescriptor *self) {
  return self->isValid();
}

#if !(defined(Q_OS_WIN) || defined(Q_QDOC))
//  bool operator==(const QSocketDescriptor &lhs, const QSocketDescriptor
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK17QSocketDescriptorS1_(
    const QSocketDescriptor *lhs,
    const QSocketDescriptor *rhs) {
  return operator==(*lhs, *rhs);
}
#endif  // !(defined(Q_OS_WIN) || defined(Q_QDOC))

#if !(defined(Q_OS_WIN) || defined(Q_QDOC))
//  bool operator!=(const QSocketDescriptor &lhs, const QSocketDescriptor
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK17QSocketDescriptorS1_(
    const QSocketDescriptor *lhs,
    const QSocketDescriptor *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif  // !(defined(Q_OS_WIN) || defined(Q_QDOC))

//  QSocketDescriptor::~QSocketDescriptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSocketDescriptorD1Ev(QSocketDescriptor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSocketDescriptor::QSocketDescriptor(const QSocketDescriptor &other)
extern "C" Q_DECL_EXPORT
QSocketDescriptor *ritual_ZN17QSocketDescriptorC1ERKS_(
    const QSocketDescriptor *other) {
  return new QSocketDescriptor(*other);
}

//  reads the data member DescriptorType QSocketDescriptor::sockfd
extern "C" Q_DECL_EXPORT
QSocketDescriptor::DescriptorType ritual_get_17QSocketDescriptor6sockfd(
    QSocketDescriptor *self) {
  return self->sockfd;
}

//  writes the data member DescriptorType QSocketDescriptor::sockfd
extern "C" Q_DECL_EXPORT
void ritual_set_17QSocketDescriptor6sockfd(
    QSocketDescriptor *self,
    QSocketDescriptor::DescriptorType value) {
  self->sockfd = value;
}
