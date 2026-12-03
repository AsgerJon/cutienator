//  Written by hand on 2026-12-03: the values D-Bus hands Python, made
//  plain, and values Python hands D-Bus, written by their D-Bus
//  signature. QtDBus hands a value of a type it has no class for, as a
//  list of numbers, a dict or a struct, packed in a QDBusArgument, and
//  wraps a variant in a QDBusVariant, an object path in a
//  QDBusObjectPath and a signature in a QDBusSignature. 'cute.CuteValue'
//  asks for the plain value: numbers, text, bytes, lists and maps of Qt,
//  which it gives Python as int, str, bytes, list and dict. The other
//  way, 'QtDBus.DBusTypes' hands a plain value and the signature it is
//  to go out as, as "a(iiay)", and gets a QDBusArgument written by it,
//  which a message carries as it is. QDBusArgument opens an array by the
//  meta-type of its elements, whose signature it asks QtDBus for; for an
//  element a struct or an array, a meta-type is made here for each
//  signature, once, which QtDBus is told writes it ('cuteTypeOf'), so
//  arrays of structs and dicts of any types go out exactly. Kept as it
//  is when the generator runs again; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qglobal.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtDBus/qdbusargument.h>
#include <QtDBus/qdbusextratypes.h>
#include <QtDBus/qdbusmetatype.h>
#include <QtDBus/qdbusunixfiledescriptor.h>
#include <QtCore/qhash.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qmutex.h>
#include <new>
#ifdef Q_OS_UNIX
#include <unistd.h>
#endif

#ifndef QT_NO_DBUS

static QVariant cutePlain(const QVariant &value);

//  The plain value of what a QDBusArgument holds at its place, read on:
//  a basic value as it is, a variant by what it holds, an array of bytes
//  as a QByteArray, any other array or a struct as a QVariantList, and a
//  dict as a QVariantMap, its keys as text.
static QVariant cutePlainArgument(const QDBusArgument &argument) {
  switch (argument.currentType()) {
  case QDBusArgument::BasicType:
    return cutePlain(argument.asVariant());
  case QDBusArgument::VariantType: {
    QDBusVariant inner;
    argument >> inner;
    return cutePlain(inner.variant());
  }
  case QDBusArgument::ArrayType: {
    if (argument.currentSignature() == QStringLiteral("ay")) {
      QByteArray bytes;
      argument >> bytes;
      return bytes;
    }
    QVariantList list;
    argument.beginArray();
    while (!argument.atEnd())
      list.append(cutePlainArgument(argument));
    argument.endArray();
    return list;
  }
  case QDBusArgument::MapType: {
    QVariantMap map;
    argument.beginMap();
    while (!argument.atEnd()) {
      argument.beginMapEntry();
      const QVariant key = cutePlainArgument(argument);
      const QVariant value = cutePlainArgument(argument);
      argument.endMapEntry();
      map.insert(key.toString(), value);
    }
    argument.endMap();
    return map;
  }
  case QDBusArgument::StructureType: {
    QVariantList list;
    argument.beginStructure();
    while (!argument.atEnd())
      list.append(cutePlainArgument(argument));
    argument.endStructure();
    return list;
  }
  default:
    return QVariant();
  }
}

//  The plain value of a value QtDBus handed over; a list or a map with
//  each of its values made plain. An open file another program handed
//  over is a new copy of its descriptor, as a number Python owns and
//  closes; none where the system passes no files.
static QVariant cutePlain(const QVariant &value) {
  const int typeId = value.metaType().id();
  if (typeId == qMetaTypeId<QDBusUnixFileDescriptor>()) {
#ifdef Q_OS_UNIX
    const QDBusUnixFileDescriptor file =
        qvariant_cast<QDBusUnixFileDescriptor>(value);
    if (file.isValid())
      return QVariant(::dup(file.fileDescriptor()));
#endif
    return QVariant();
  }
  if (typeId == qMetaTypeId<QDBusArgument>())
    return cutePlainArgument(qvariant_cast<QDBusArgument>(value));
  if (typeId == qMetaTypeId<QDBusVariant>())
    return cutePlain(qvariant_cast<QDBusVariant>(value).variant());
  if (typeId == qMetaTypeId<QDBusObjectPath>())
    return qvariant_cast<QDBusObjectPath>(value).path();
  if (typeId == qMetaTypeId<QDBusSignature>())
    return qvariant_cast<QDBusSignature>(value).signature();
  if (typeId == QMetaType::QVariantList) {
    QVariantList list;
    for (const QVariant &each : value.toList())
      list.append(cutePlain(each));
    return list;
  }
  if (typeId == QMetaType::QVariantMap) {
    QVariantMap map;
    const QVariantMap given = value.toMap();
    for (auto it = given.cbegin(); it != given.cend(); ++it)
      map.insert(it.key(), cutePlain(it.value()));
    return map;
  }
  return value;
}

//  Gives a new QVariant Python owns: the plain value of one QtDBus
//  handed over.
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_dbus_plain(const QVariant *value) {
  return new QVariant(cutePlain(*value));
}

//  The length of the one complete type a signature begins with, as 3
//  of "a{sv}i" ... 5: one letter, an array and its element, or all up to
//  the bracket closing a struct or a dict entry.
static qsizetype cuteTypeLength(const QByteArray &signature,
                                qsizetype at = 0) {
  if (at >= signature.size())
    return 0;
  const char code = signature.at(at);
  if (code == 'a')
    return 1 + cuteTypeLength(signature, at + 1);
  if (code == '(' || code == '{') {
    const char closing = code == '(' ? ')' : '}';
    qsizetype depth = 0;
    for (qsizetype i = at; i < signature.size(); ++i) {
      const char each = signature.at(i);
      if (each == '(' || each == '{')
        ++depth;
      else if (each == ')' || each == '}')
        --depth;
      if (depth == 0 && each == closing)
        return i - at + 1;
    }
    return signature.size() - at;
  }
  return 1;
}

static QMetaType cuteTypeOf(const QByteArray &signature);

//  Writes a value of the one complete type 'signature' names that holds
//  nothing: a 0, empty text, an empty array or dict, a struct of such.
//  QtDBus asks for it of a meta-type 'cuteTypeOf' made, to learn its
//  signature from what is written.
static void cuteWriteEmpty(QDBusArgument &argument,
                           const QByteArray &signature) {
  switch (signature.at(0)) {
  case 'y': argument << uchar(0); return;
  case 'b': argument << false; return;
  case 'n': argument << short(0); return;
  case 'q': argument << ushort(0); return;
  case 'i': argument << int(0); return;
  case 'u': argument << uint(0); return;
  case 'x': argument << qlonglong(0); return;
  case 't': argument << qulonglong(0); return;
  case 'd': argument << double(0); return;
  case 's': argument << QString(); return;
  case 'o': argument << QDBusObjectPath(QStringLiteral("/")); return;
  case 'g': argument << QDBusSignature(QStringLiteral("")); return;
  case 'v': argument << QDBusVariant(QVariant(0)); return;
  case 'h': argument << QDBusUnixFileDescriptor(); return;
  case 'a': {
    const QByteArray element = signature.mid(1);
    if (element.startsWith('{')) {
      const QByteArray inner = element.mid(1, element.size() - 2);
      const qsizetype keyLength = cuteTypeLength(inner);
      argument.beginMap(cuteTypeOf(inner.left(keyLength)),
                        cuteTypeOf(inner.mid(keyLength)));
      argument.endMap();
    } else {
      argument.beginArray(cuteTypeOf(element));
      argument.endArray();
    }
    return;
  }
  case '(': {
    const QByteArray inner = signature.mid(1, signature.size() - 2);
    argument.beginStructure();
    for (qsizetype at = 0; at < inner.size();) {
      const qsizetype length = cuteTypeLength(inner, at);
      cuteWriteEmpty(argument, inner.mid(at, length));
      at += length;
    }
    argument.endStructure();
    return;
  }
  default:
    return;
  }
}

//  A meta-type made for one D-Bus signature: the description Qt keeps
//  of a type, with the signature, and its name, "CuteDBus<(iiay)>".
//  A value of it holds where its signature is, so the function writing
//  it knows which: QtDBus hands that function a value made by the
//  description's own constructor.
struct CuteSignatureType : QtPrivate::QMetaTypeInterface {
  QByteArray signature;
  QByteArray typeName;
};

struct CuteSignatureValue {
  const QByteArray *signature;
};

static void cuteSignatureMake(const QtPrivate::QMetaTypeInterface *type,
                              void *where) {
  new (where) CuteSignatureValue{
      &static_cast<const CuteSignatureType *>(type)->signature};
}

static void cuteSignatureCopy(const QtPrivate::QMetaTypeInterface *,
                              void *where, const void *from) {
  new (where) CuteSignatureValue(
      *static_cast<const CuteSignatureValue *>(from));
}

static void cuteSignatureMove(const QtPrivate::QMetaTypeInterface *,
                              void *where, void *from) {
  new (where) CuteSignatureValue(
      *static_cast<const CuteSignatureValue *>(from));
}

static void cuteSignatureDrop(const QtPrivate::QMetaTypeInterface *,
                              void *) {}

static void cuteSignatureWrite(QDBusArgument &argument, const void *value) {
  cuteWriteEmpty(argument,
                 *static_cast<const CuteSignatureValue *>(value)->signature);
}

static void cuteSignatureRead(const QDBusArgument &, void *) {}

//  The meta-type QDBusArgument opens an array or a dict of elements of
//  a signature by: Qt's own for a basic type, text, bytes, a list of
//  text and a variant; for a struct or an array one made here, once for
//  each signature, and kept as long as the program runs, which QtDBus
//  is told is written by 'cuteWriteEmpty'.
static QMetaType cuteTypeOf(const QByteArray &signature) {
  if (signature == "y") return QMetaType::fromType<uchar>();
  if (signature == "b") return QMetaType::fromType<bool>();
  if (signature == "n") return QMetaType::fromType<short>();
  if (signature == "q") return QMetaType::fromType<ushort>();
  if (signature == "i") return QMetaType::fromType<int>();
  if (signature == "u") return QMetaType::fromType<uint>();
  if (signature == "x") return QMetaType::fromType<qlonglong>();
  if (signature == "t") return QMetaType::fromType<qulonglong>();
  if (signature == "d") return QMetaType::fromType<double>();
  if (signature == "s") return QMetaType::fromType<QString>();
  if (signature == "o") return QMetaType::fromType<QDBusObjectPath>();
  if (signature == "g") return QMetaType::fromType<QDBusSignature>();
  if (signature == "v") return QMetaType::fromType<QDBusVariant>();
  if (signature == "h")
    return QMetaType::fromType<QDBusUnixFileDescriptor>();
  if (signature == "ay") return QMetaType::fromType<QByteArray>();
  if (signature == "as") return QMetaType::fromType<QStringList>();
  static QRecursiveMutex lock;
  static QHash<QByteArray, QMetaType> made;
  QMutexLocker locker(&lock);
  const auto found = made.constFind(signature);
  if (found != made.cend())
    return *found;
  auto *type = new CuteSignatureType();
  type->revision = QtPrivate::QMetaTypeInterface::CurrentRevision;
  type->alignment = alignof(CuteSignatureValue);
  type->size = sizeof(CuteSignatureValue);
  type->flags = QMetaType::NeedsConstruction | QMetaType::NeedsDestruction
                | QMetaType::NeedsCopyConstruction
                | QMetaType::NeedsMoveConstruction;
  type->signature = signature;
  type->typeName = "CuteDBus<" + signature + ">";
  type->name = type->typeName.constData();
  type->defaultCtr = &cuteSignatureMake;
  type->copyCtr = &cuteSignatureCopy;
  type->moveCtr = &cuteSignatureMove;
  type->dtor = &cuteSignatureDrop;
  const QMetaType metaType(type);
  metaType.id();
  QDBusMetaType::registerMarshallOperators(metaType, &cuteSignatureWrite,
                                           &cuteSignatureRead);
  made.insert(signature, metaType);
  return metaType;
}

//  Writes one plain value into a QDBusArgument as the one complete type
//  'signature' names: a number of that exact size, text, an object
//  path or signature from text, a variant around the value as it is,
//  bytes, an array of each element of a list, a dict of each entry of a
//  map, its keys made the key type, and a struct of each value of a
//  list, in order.
static void cuteWrite(QDBusArgument &argument, const QByteArray &signature,
                      const QVariant &value) {
  switch (signature.at(0)) {
  case 'y': argument << uchar(value.toUInt()); return;
  case 'b': argument << value.toBool(); return;
  case 'n': argument << short(value.toInt()); return;
  case 'q': argument << ushort(value.toUInt()); return;
  case 'i': argument << value.toInt(); return;
  case 'u': argument << value.toUInt(); return;
  case 'x': argument << value.toLongLong(); return;
  case 't': argument << value.toULongLong(); return;
  case 'd': argument << value.toDouble(); return;
  case 's': argument << value.toString(); return;
  case 'o':
    if (value.metaType() == QMetaType::fromType<QDBusObjectPath>())
      argument << qvariant_cast<QDBusObjectPath>(value);
    else
      argument << QDBusObjectPath(value.toString());
    return;
  case 'g':
    if (value.metaType() == QMetaType::fromType<QDBusSignature>())
      argument << qvariant_cast<QDBusSignature>(value);
    else
      argument << QDBusSignature(value.toString());
    return;
  case 'v':
    if (value.metaType() == QMetaType::fromType<QDBusVariant>())
      argument << qvariant_cast<QDBusVariant>(value);
    else
      argument << QDBusVariant(value);
    return;
  case 'h':
    //  An open file, by the number of its descriptor, which Qt copies:
    //  the one given stays the giver's.
    if (value.metaType() == QMetaType::fromType<QDBusUnixFileDescriptor>())
      argument << qvariant_cast<QDBusUnixFileDescriptor>(value);
    else
      argument << QDBusUnixFileDescriptor(value.toInt());
    return;
  case 'a': {
    const QByteArray element = signature.mid(1);
    if (element == "y") {
      argument << value.toByteArray();
      return;
    }
    if (element.startsWith('{')) {
      const QByteArray inner = element.mid(1, element.size() - 2);
      const qsizetype keyLength = cuteTypeLength(inner);
      const QByteArray keyType = inner.left(keyLength);
      const QByteArray valueType = inner.mid(keyLength);
      argument.beginMap(cuteTypeOf(keyType), cuteTypeOf(valueType));
      const QVariantMap map = value.toMap();
      for (auto it = map.cbegin(); it != map.cend(); ++it) {
        argument.beginMapEntry();
        cuteWrite(argument, keyType, QVariant(it.key()));
        cuteWrite(argument, valueType, it.value());
        argument.endMapEntry();
      }
      argument.endMap();
      return;
    }
    argument.beginArray(cuteTypeOf(element));
    for (const QVariant &each : value.toList())
      cuteWrite(argument, element, each);
    argument.endArray();
    return;
  }
  case '(': {
    const QByteArray inner = signature.mid(1, signature.size() - 2);
    const QVariantList fields = value.toList();
    argument.beginStructure();
    qsizetype at = 0;
    for (const QVariant &field : fields) {
      const qsizetype length = cuteTypeLength(inner, at);
      cuteWrite(argument, inner.mid(at, length), field);
      at += length;
    }
    argument.endStructure();
    return;
  }
  default:
    return;
  }
}

//  Gives a new QVariant Python owns, holding a QDBusArgument with one
//  plain value written as the one complete type 'signature' names; see
//  'cuteWrite'. Python checks the value fits the signature first.
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_dbus_marshal(const char *signature,
                                   const QVariant *value) {
  QDBusArgument argument;
  cuteWrite(argument, QByteArray(signature), *value);
  return new QVariant(QVariant::fromValue(argument));
}

#endif  // QT_NO_DBUS
