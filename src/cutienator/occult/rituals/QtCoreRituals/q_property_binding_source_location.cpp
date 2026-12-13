//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_set_30QPropertyBindingSourceLocation8fileName and
//  ritual_set_30QPropertyBindingSourceLocation12functionName, rewritten by
//  hand on 2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt. The
//  member keeps the address of the letters it is given, and Python frees the
//  letters it hands over when the call returns: each of these rituals gives
//  the member a copy that lives as long as the program, as FieldExpert now
//  writes it.
#include <QtCore/qproperty.h>
#include <QtCore/qmetatype.h>

//  QPropertyBindingSourceLocation::QPropertyBindingSourceLocation()
extern "C" Q_DECL_EXPORT
QPropertyBindingSourceLocation *ritual_ZN30QPropertyBindingSourceLocationC1Ev() {
  return new QPropertyBindingSourceLocation();
}

#if defined(__cpp_lib_experimental_source_location)
//  QPropertyBindingSourceLocation::QPropertyBindingSourceLocation(const
//      std::experimental::source_location &cppLocation)
extern "C" Q_DECL_EXPORT
QPropertyBindingSourceLocation *ritual_ZN30QPropertyBindingSourceLocationC1ERKNSt12experimental15fundamentals_v215source_locationE(
    const std::experimental::source_location *cppLocation) {
  return new QPropertyBindingSourceLocation(*cppLocation);
}
#endif  // defined(__cpp_lib_experimental_source_location)

//  QPropertyBindingSourceLocation::QPropertyBindingSourceLocation(const
//      QPropertyBindingSourceLocation &other)
extern "C" Q_DECL_EXPORT
QPropertyBindingSourceLocation *ritual_ZN30QPropertyBindingSourceLocationC1ERKS_(
    const QPropertyBindingSourceLocation *other) {
  return new QPropertyBindingSourceLocation(*other);
}

//  QPropertyBindingSourceLocation::~QPropertyBindingSourceLocation()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QPropertyBindingSourceLocationD1Ev(
    QPropertyBindingSourceLocation *self) {
  delete self;
}

//  reads the data member const char *
//      QPropertyBindingSourceLocation::fileName
extern "C" Q_DECL_EXPORT
const char *ritual_get_30QPropertyBindingSourceLocation8fileName(
    QPropertyBindingSourceLocation *self) {
  return self->fileName;
}

//  writes the data member const char *
//      QPropertyBindingSourceLocation::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_30QPropertyBindingSourceLocation8fileName(
    QPropertyBindingSourceLocation *self,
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
  self->fileName = kept;
}

//  reads the data member const char *
//      QPropertyBindingSourceLocation::functionName
extern "C" Q_DECL_EXPORT
const char *ritual_get_30QPropertyBindingSourceLocation12functionName(
    QPropertyBindingSourceLocation *self) {
  return self->functionName;
}

//  writes the data member const char *
//      QPropertyBindingSourceLocation::functionName
extern "C" Q_DECL_EXPORT
void ritual_set_30QPropertyBindingSourceLocation12functionName(
    QPropertyBindingSourceLocation *self,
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
  self->functionName = kept;
}

//  reads the data member quint32 QPropertyBindingSourceLocation::line
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QPropertyBindingSourceLocation4line(
    QPropertyBindingSourceLocation *self) {
  return self->line;
}

//  writes the data member quint32 QPropertyBindingSourceLocation::line
extern "C" Q_DECL_EXPORT
void ritual_set_30QPropertyBindingSourceLocation4line(
    QPropertyBindingSourceLocation *self,
    quint32 value) {
  self->line = value;
}

//  reads the data member quint32 QPropertyBindingSourceLocation::column
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QPropertyBindingSourceLocation6column(
    QPropertyBindingSourceLocation *self) {
  return self->column;
}

//  writes the data member quint32 QPropertyBindingSourceLocation::column
extern "C" Q_DECL_EXPORT
void ritual_set_30QPropertyBindingSourceLocation6column(
    QPropertyBindingSourceLocation *self,
    quint32 value) {
  self->column = value;
}

//  the QMetaType of QPropertyBindingSourceLocation, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPropertyBindingSourceLocation() {
  return new QMetaType(QMetaType::fromType<QPropertyBindingSourceLocation>());
}
