//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qstringconverter_base.h, Qt 6.12.0. Changes made here are lost,
//  save ritual_set_16QStringConverter9Interface4name, rewritten by hand on
//  2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt. The member
//  keeps the address of the letters it is given, and Python frees the
//  letters it hands over when the call returns: this ritual gives the member
//  a copy that lives as long as the program, as FieldExpert now writes it.
#include <QtCore/qstringconverter.h>
#include <QtCore/qmetatype.h>

//  QStringConverter::Interface::Interface()
extern "C" Q_DECL_EXPORT
QStringConverter::Interface *ritual_ZN16QStringConverter9InterfaceC1Ev() {
  return new QStringConverter::Interface();
}

//  QStringConverter::Interface::Interface(const QStringConverter::Interface
//      &other)
extern "C" Q_DECL_EXPORT
QStringConverter::Interface *ritual_ZN16QStringConverter9InterfaceC1ERKS0_(
    const QStringConverter::Interface *other) {
  return new QStringConverter::Interface(*other);
}

//  QStringConverter::Interface::~Interface()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QStringConverter9InterfaceD1Ev(
    QStringConverter::Interface *self) {
  delete self;
}

//  reads the data member const char * QStringConverter::Interface::name
extern "C" Q_DECL_EXPORT
const char *ritual_get_16QStringConverter9Interface4name(
    QStringConverter::Interface *self) {
  return self->name;
}

//  writes the data member const char * QStringConverter::Interface::name
extern "C" Q_DECL_EXPORT
void ritual_set_16QStringConverter9Interface4name(
    QStringConverter::Interface *self,
    const char *value) {
  //  The letters Python hands over live for this call alone,
  //  and the member keeps their address: it is given a copy
  //  that lives as long as the program, one for each text.
  struct Kept {
    const char *text;
    Kept *next;
  };
  static QAtomicPointer<Kept> keptFirst;
  const char *letters = value;
  const char *kept = nullptr;
  if (letters != nullptr) {
    Kept *head = keptFirst.loadAcquire();
    for (Kept *one = head; one != nullptr && kept == nullptr;
         one = one->next) {
      const char *given = letters;
      const char *known = one->text;
      while (*given != '\0' && *given == *known) {
        ++given;
        ++known;
      }
      if (*given == *known)
        kept = one->text;
    }
    if (kept == nullptr) {
      qsizetype size = 0;
      while (letters[size] != '\0')
        ++size;
      char *copy = new char[size + 1];
      for (qsizetype index = 0; index <= size; ++index)
        copy[index] = letters[index];
      Kept *made = new Kept{copy, head};
      while (!keptFirst.testAndSetOrdered(head, made)) {
        head = keptFirst.loadAcquire();
        made->next = head;
      }
      kept = copy;
    }
  }
  self->name = kept;
}

//  reads the data member DecoderFn QStringConverter::Interface::toUtf16
extern "C" Q_DECL_EXPORT
void *ritual_get_16QStringConverter9Interface7toUtf16(
    QStringConverter::Interface *self) {
  return reinterpret_cast<void *>(self->toUtf16);
}

//  writes the data member DecoderFn QStringConverter::Interface::toUtf16
extern "C" Q_DECL_EXPORT
void ritual_set_16QStringConverter9Interface7toUtf16(
    QStringConverter::Interface *self,
    void *value) {
  self->toUtf16 = reinterpret_cast<QStringConverter::Interface::DecoderFn>(value);
}

//  reads the data member LengthFn QStringConverter::Interface::toUtf16Len
extern "C" Q_DECL_EXPORT
void *ritual_get_16QStringConverter9Interface10toUtf16Len(
    QStringConverter::Interface *self) {
  return reinterpret_cast<void *>(self->toUtf16Len);
}

//  writes the data member LengthFn QStringConverter::Interface::toUtf16Len
extern "C" Q_DECL_EXPORT
void ritual_set_16QStringConverter9Interface10toUtf16Len(
    QStringConverter::Interface *self,
    void *value) {
  self->toUtf16Len = reinterpret_cast<QStringConverter::Interface::LengthFn>(value);
}

//  reads the data member EncoderFn QStringConverter::Interface::fromUtf16
extern "C" Q_DECL_EXPORT
void *ritual_get_16QStringConverter9Interface9fromUtf16(
    QStringConverter::Interface *self) {
  return reinterpret_cast<void *>(self->fromUtf16);
}

//  writes the data member EncoderFn QStringConverter::Interface::fromUtf16
extern "C" Q_DECL_EXPORT
void ritual_set_16QStringConverter9Interface9fromUtf16(
    QStringConverter::Interface *self,
    void *value) {
  self->fromUtf16 = reinterpret_cast<QStringConverter::Interface::EncoderFn>(value);
}

//  reads the data member LengthFn QStringConverter::Interface::fromUtf16Len
extern "C" Q_DECL_EXPORT
void *ritual_get_16QStringConverter9Interface12fromUtf16Len(
    QStringConverter::Interface *self) {
  return reinterpret_cast<void *>(self->fromUtf16Len);
}

//  writes the data member LengthFn QStringConverter::Interface::fromUtf16Len
extern "C" Q_DECL_EXPORT
void ritual_set_16QStringConverter9Interface12fromUtf16Len(
    QStringConverter::Interface *self,
    void *value) {
  self->fromUtf16Len = reinterpret_cast<QStringConverter::Interface::LengthFn>(value);
}

//  the QMetaType of QStringConverter::Interface, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStringConverter_Interface() {
  return new QMetaType(QMetaType::fromType<QStringConverter::Interface>());
}
