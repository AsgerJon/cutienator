//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsocketnotifier.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_socket_descriptor_number, written by hand on 2026-12-07 and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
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

//  Written by hand on 2026-12-07, for QSocketDescriptor.__int__: Qt's
//  'operator DescriptorType()', the descriptor as a whole number of 64
//  bits on every system. DescriptorType is an 'int' on Linux and macOS and
//  a 'Qt::HANDLE', an address, on Windows, where the ritual of the operator
//  above gives the address through a sigil of an 'int' and loses its
//  upper half; a native handle is its whole number in Python.
extern "C" Q_DECL_EXPORT
long long ritual_cute_socket_descriptor_number(
    const QSocketDescriptor *self) {
  const QSocketDescriptor::DescriptorType descriptor = *self;
#if defined(Q_OS_WIN)
  return static_cast<long long>(reinterpret_cast<qintptr>(descriptor));
#else
  return static_cast<long long>(descriptor);
#endif  // defined(Q_OS_WIN)
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSocketDescriptor, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSocketDescriptor() {
  return new QMetaType(QMetaType::fromType<QSocketDescriptor>());
}
