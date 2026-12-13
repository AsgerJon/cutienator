//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_set_25QMetaMethodReturnArgument4name, rewritten by hand on
//  2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt. The member
//  keeps the address of the letters it is given, and Python frees the
//  letters it hands over when the call returns: this ritual gives the member
//  a copy that lives as long as the program, as FieldExpert now writes it.
#include <QtCore/qobjectdefs.h>
#include <QtCore/qmetatype.h>

//  QMetaMethodReturnArgument::QMetaMethodReturnArgument()
extern "C" Q_DECL_EXPORT
QMetaMethodReturnArgument *ritual_ZN25QMetaMethodReturnArgumentC1Ev() {
  return new QMetaMethodReturnArgument();
}

//  QMetaMethodReturnArgument::QMetaMethodReturnArgument(const
//      QMetaMethodReturnArgument &other)
extern "C" Q_DECL_EXPORT
QMetaMethodReturnArgument *ritual_ZN25QMetaMethodReturnArgumentC1ERKS_(
    const QMetaMethodReturnArgument *other) {
  return new QMetaMethodReturnArgument(*other);
}

//  QMetaMethodReturnArgument::~QMetaMethodReturnArgument()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QMetaMethodReturnArgumentD1Ev(
    QMetaMethodReturnArgument *self) {
  delete self;
}

//  reads the data member const char * QMetaMethodReturnArgument::name
extern "C" Q_DECL_EXPORT
const char *ritual_get_25QMetaMethodReturnArgument4name(
    QMetaMethodReturnArgument *self) {
  return self->name;
}

//  writes the data member const char * QMetaMethodReturnArgument::name
extern "C" Q_DECL_EXPORT
void ritual_set_25QMetaMethodReturnArgument4name(
    QMetaMethodReturnArgument *self,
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

//  reads the data member void * QMetaMethodReturnArgument::data
extern "C" Q_DECL_EXPORT
void *ritual_get_25QMetaMethodReturnArgument4data(
    QMetaMethodReturnArgument *self) {
  return self->data;
}

//  writes the data member void * QMetaMethodReturnArgument::data
extern "C" Q_DECL_EXPORT
void ritual_set_25QMetaMethodReturnArgument4data(
    QMetaMethodReturnArgument *self,
    void *value) {
  self->data = value;
}

//  the QMetaType of QMetaMethodReturnArgument, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaMethodReturnArgument() {
  return new QMetaType(QMetaType::fromType<QMetaMethodReturnArgument>());
}
